import uuid 
import jwt 
from fastapi import APIRouter , HTTPException, status ,Header, Depends
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials, HTTPBasic, HTTPBasicCredentials
from app.schemas import IssueCreate, IssueUpdate, IssueOut , ConsumerData,EncData
from app.authstore import load_users, save_users
from time import time
from app.utils.helper.encryption import encrypt, decrypt
from app.utils.helper.tokenHelper import verifyToken, generateToken,authorizeToken


router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

@router.post("/register")
async def register(consumerid: str,consumerkey : str):
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:
        data = load_users()
        for user in data:
            if user["consumerId"] == consumerid and user["consumerKey"] == consumerkey:
                retVal["status"]=True
                retVal["message"]="User already exists"
                retVal["status_code"]= status.HTTP_400_BAD_REQUEST
                return retVal
            
        new_user = ConsumerData(
            consumerId=consumerid,
            consumerKey=consumerkey,
            secret=str(uuid.uuid4()),
            enc=EncData.generate()
        )

        data.append(new_user.model_dump())
        save_users(data)
        enc_claims = encrypt({"consumerId": consumerid,"secret":new_user.secret,'consumerkey':new_user.consumerKey},new_user.enc.key, new_user.enc.iv)
        raw_payload = {
            "consumerId": consumerid,
            "iat": int(time()),
            "exp": int(time()) + (365*24*3600),  # authorization token expires in 1 year(depends upon vendors requirement)
            "iv" : new_user.enc.iv,
            "jti" : str(uuid.uuid4()),
            "claims": enc_claims
        }
        token = generateToken(raw_payload, new_user.secret)
        retVal["status"]=True
        retVal["message"]="User registered successfully"
        retVal["data"]= {"token": token}
        retVal["status_code"]= status.HTTP_201_CREATED
        return retVal
    except Exception as e:    
        retVal["message"]=str(e)
        return retVal
    

@router.post("/token")
async def token(scopes : list[str] | None = Header(),credentials: HTTPAuthorizationCredentials = HTTPBearer(),consumerId: str =Header()):
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:
        print("consumerId:",consumerId.strip())
        verifyResult = authorizeToken(credentials.credentials,consumerId)
        if not verifyResult["status"]:
            retVal["message"]=verifyResult["message"]
            retVal["status_code"]= status.HTTP_401_UNAUTHORIZED
        else:
            raw_payload = verifyResult["data"]
            raw_payload.update({
                "exp": int(time()) + 3600,
                "iat": int(time())
            })
            generateTokenResult = generateToken(raw_payload, raw_payload["secret"])
            retVal["status"]=True
            retVal["message"]="Token generated successfully"
            retVal["data"]= {"token": generateTokenResult}
            retVal["status_code"]= status.HTTP_200_OK       
        return retVal
    except Exception as e:    
        retVal["message"]=str(e)
        return retVal



