from pydantic import BaseModel
from typing import List
from app.schemas.pagination import PaginationSchema
from datetime import datetime
from typing import Optional
class BaseProject(BaseModel):
    title:str
    documentations:Optional[List[str]]
    body:str
    certificate:Optional[str]
    specifications:str

class Project(BaseProject):
    id:str
    createdAt:Optional[datetime]
    updatedAt:Optional[datetime]
class GetProject(BaseModel):
    data:List[Project]
    total:Optional[int]
    pagination:PaginationSchema

class EditProject(BaseProject):
    token:str
    old_documents:Optional[List[str]]


class CreateProject(BaseProject):
    token:str


class DeleteProject(BaseModel):
    success:bool

