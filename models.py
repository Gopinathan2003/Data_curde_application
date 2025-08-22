from database import Base
from sqlalchemy import Column, Integer, String, LargeBinnary



class Excelfile(Base):
    __tablename__ = "excel_files"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    content = Column(LargeBinary, nullable=False) # BLOB # store binary Excel data

    def __repr__(self):
        return f"ExcelFile(id={self.id}, name={self.name})"