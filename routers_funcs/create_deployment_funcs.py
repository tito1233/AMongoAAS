from fastapi import  HTTPException
from sqlalchemy.orm import Session
import re
from config import USERNAME_MIN_LENGTH,USERNAME_MIN_DIGITS
from deployment_postgers import engine
from deployment_postgers.db_crator import TabledDeployment, Status


def check_min_username_length(username: str):
    if len(username) < USERNAME_MIN_LENGTH:
        raise HTTPException(status_code=400, detail="Username too short, must be at least 3 characters")

def check_if_username_has_number(username: str):
    digits = "".join(re.findall(r'\d+', username))
    if not digits:
        raise HTTPException(status_code=400, detail="Username must have a number")

def change_username_if_needed(db_name:str,username: str):
    user = "".join(re.findall(r'[a-zA-Z]+', username))
    digits = "".join(re.findall(r'\d+', username))
    if len(digits) < USERNAME_MIN_DIGITS:
        formatted_num = digits.zfill(USERNAME_MIN_DIGITS)
    else:
        formatted_num = digits
    prefix = f"{user}{formatted_num}-"
    if not db_name.startswith(prefix):
        raise HTTPException(status_code=400, detail=f"db_name must start with {prefix}")

def save_deployment_to_db(db_name: str, username: str):
    with Session(engine) as session:
        try:
            new_dep = TabledDeployment(
                db_name=db_name,
                username=username,
                status=Status.CREATED
            )
            session.add(new_dep)
            session.commit()
            session.refresh(new_dep)
            return new_dep.id
        except Exception:
            session.rollback()
            raise HTTPException(status_code=500, detail="Database creation error")
