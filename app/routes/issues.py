import uuid 
from fastapi import APIRouter, Depends , HTTPException, status
from app.schemas import IssueCreate, IssueUpdate, IssueOut,ApiResponse
from app.storage import load_data, save_data
from app.utils.config.dbConfig import get_db,executeSp
from sqlalchemy import text

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])

@router.get("/")
async def get_issues():
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:
        db = next(get_db())
        result = executeSp("spx_cyk_get_issues",{},db)
        if result["status"]:
            retVal["status"]=True
            retVal["message"]="Data fetched successfully"
            retVal["data"]=result["data"]
            retVal["status_code"]= status.HTTP_200_OK
        #result = db.execute(text("EXEC spx_cyk_get_issues"))
        else:
            retVal["message"]=result["message"] 
    except Exception as e:  
        retVal["message"]=str(e)
    return retVal



@router.post("/")
async def create_issue(payload: IssueCreate):
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:    
        db = next(get_db())
        params = {
            "title": payload.title,
            "description": payload.description,
            "status": payload.status,
            "priority": payload.priority
        }
        
        result = executeSp("spx_cyk_issue_save",params,db)
        if result["status"]:
            retVal["status"]=True
            retVal["message"]="Issue created successfully"
            retVal["data"]=result["data"]
            retVal["status_code"]= status.HTTP_201_CREATED
        else:
            retVal["message"]=result["message"]
        return retVal
    except Exception as e:
        retVal["message"]=str(e)
        return retVal
        

@router.get("/{issue_id}")
async def get_issue(issue_id: str):
    retVal = {"status":False,"message":"Internal Server Error","data":None,"status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}
    try:
        db = next(get_db())
        params = {"id": issue_id}
        result = executeSp("spx_cyk_get_issue_by_id",params,db)
        if result["status"]:
            if result["data"]:
                retVal["status"]=True
                retVal["message"]="Issue fetched successfully"
                retVal["data"]=result["data"][0] 
                retVal["status_code"]= status.HTTP_200_OK
            else:
                retVal["message"]="Issue not found"
                retVal["status_code"]= status.HTTP_404_NOT_FOUND
        else:
            retVal["message"]=result["message"]
        return retVal
    except Exception as e:
        retVal["message"]=str(e)
        return retVal  
    

@router.put("/{issue_id}")
async def update_issue(issue_id: str, payload: IssueUpdate):
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            if payload.title is not None:
                issue["title"] = payload.title
            if payload.description is not None:
                issue["description"] = payload.description
            if payload.status is not None:
                issue["status"] = payload.status
            if payload.priority is not None:
                issue["priority"] = payload.priority
            save_data(issues)
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")

@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_issue(issue_id: str):
    """delete an issue by ID."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            del issues[index]
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")