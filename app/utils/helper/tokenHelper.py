import jwt
from app.utils.helper.encryption import encrypt, decrypt
from app.authstore import load_users, save_users
import time

def authorizeToken(token, consumerId):
    retVal = {"status": False, "message": "Internal Server Error", "data": None, "status_code": 500}
    try:
        print("consumerId in authorizeToken:", consumerId.strip())
        raw_payload = jwt.decode(
            token,
            options={"verify_signature": False},
            algorithms=["HS256"]
        ).get("data", {})

        enc_claims = raw_payload.get("claims", "")
        data = load_users()
        decrypted_claims = None
        print("raw_payload:",enc_claims)
        for user in data:
            if user.get("consumerId") == consumerId:   
                print("User found:", user)
                decrypted_claims = decrypt(enc_claims, user.get("enc", {}).get("key", ""),  user.get("enc", {}).get("iv", ""))
                print("decrypted_claims:",decrypted_claims)
                break  

        if not raw_payload or not decrypted_claims:   
            retVal["message"] = "Invalid token: Missing payload"
            retVal["status_code"] = 401
        else:
            raw_payload["secret"] = decrypted_claims.get("secret", "")  
            retVal["status"] = True
            retVal["message"] = "Token authorized successfully"
            retVal["data"] = raw_payload
            retVal["status_code"] = 200

        return retVal

    except Exception as e:
        retVal["message"] = f"Token authorization failed: {str(e)}"
        return retVal   
    
def verifyToken(token):
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": 500}
    try:
        raw_payload = jwt.decode(token, options={"verify_signature": False},algorithms=["HS256"],verify=False).get("data", {})
        exp = raw_payload.get("exp")
        iat = raw_payload.get("iat")

        if not exp or not iat:
            retVal["message"] = "Invalid token: Missing 'exp' or 'iat' claims"
            retVal["status_code"] = 401
            return retVal
        
        current_time = int(time.time())

        if current_time > exp:
            retVal["message"] = "Token has expired"
            retVal["status_code"] = 401
            return retVal

        retVal["status"]=True
        retVal["message"]="Token is valid"
        retVal["data"]=raw_payload
        retVal["status_code"]= 200
        return retVal
    except Exception as e:
        retVal["message"] = f"Token verification failed: {str(e)}"
        return retVal

def generateToken(payload, secret):
    try:
        retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": 500}
        token = jwt.encode({"data": payload}, secret, algorithm="HS256")
        retVal["status"]=True
        retVal["message"]="Token generated successfully"
        retVal["data"]= {"token": token}
        retVal["status_code"]= 200
        return retVal
    except Exception as e:
        retVal["message"] = f"Token generation failed: {str(e)}"
        return retVal

