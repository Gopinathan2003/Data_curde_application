from pydantic import BaseModel
from typing import Optional, List


class ExcelFileBase(BaseModel):
    name: str


class ExcelFile(ExcelFileBase):
    id: int 

    class Config:
        from_attributes = True


class ExcelData(ExcelFile): # changes
    data : List[List[Optional[str]]]