from fastapi import UploadFile
from sqlalchemy.orm import Session
from modles import ExcelFile



def create_file(db: Session, file: UploadFile):
    contents = file.file.read()
    db_file = ExcelFile(name=file.filename, content= contents)
    db.add(db_file)
    db.commit()
    db.refresh(db_file)
    return db_file