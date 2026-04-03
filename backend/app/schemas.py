from enum import Enum
from pydantic import BaseModel ,Field
from typing import Optional,Any
import os

class IssueStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"


class ApiResponse(BaseModel):
    status: bool
    message: str
    data: Any
    status_code: int

class IssuePriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class EncData(BaseModel):
    key: str = Field(..., example="encryption_key")
    iv: str = Field(..., example="initialization_vector")
    @classmethod
    def generate(cls) -> "EncData":
        return cls(
            key=os.urandom(32).hex(),  # 256-bit key
            iv=os.urandom(16).hex()    # 128-bit IV
        )

class ConsumerData(BaseModel):
    consumerId: str = Field(..., example="user123")
    consumerKey: str = Field(..., example="pass123")
    secret : str
    enc : EncData


class IssueCreate(BaseModel):
    title: str = Field(..., example="Sample Issue Title")
    description: Optional[str] = Field(None, example="Detailed description of the issue.")
    status: IssueStatus = Field(IssueStatus.OPEN, example=IssueStatus.OPEN)
    priority: IssuePriority = Field(IssuePriority.MEDIUM, example=IssuePriority.MEDIUM)

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(None, example="Updated Issue Title")
    description: Optional[str] = Field(None, example="Updated detailed description of the issue.")
    priority : Optional[IssuePriority] = Field(None, example=IssuePriority.HIGH)
    status : Optional[IssueStatus] = Field(None, example=IssueStatus.IN_PROGRESS)

class IssueOut(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: IssueStatus
    priority: IssuePriority