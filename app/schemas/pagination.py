from pydantic import BaseModel
from typing import List
class PaginationSchema(BaseModel):
    next:int  |None = None
    prev:int  |None = None
    nums:List[int] = []