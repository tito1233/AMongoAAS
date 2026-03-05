import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
import re
from config import USERNAME_MIN_DIGITS

from deployment_postgers.db_crator import TabledDeployment


def validate_uuid_format(id_str: str) -> uuid.UUID:
    try:
        return uuid.UUID(id_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid ID format")

def get_deployment(session: Session, deployment_id: uuid.UUID):
    deployment = session.get(TabledDeployment, deployment_id)
    if not deployment:
        raise HTTPException(status_code=404, detail="Deployment not found")
    return deployment


def check_update_prefix(new_db_name: str, username: str):
    user = "".join(re.findall(r'[a-zA-Z]+', username))
    digits = "".join(re.findall(r'\d+', username))
    if len(digits) < USERNAME_MIN_DIGITS:
        formatted_num = digits.zfill(USERNAME_MIN_DIGITS)
    else:
        formatted_num = digits
    prefix = f"{user}{formatted_num}-"
    if not new_db_name.startswith(prefix):
        raise HTTPException(status_code=400, detail=f"db_name must start with {prefix}")


def name_changer (session: Session, deployment: TabledDeployment, new_name: str):
    try:
        deployment.db_name = new_name
        session.commit()
    except Exception:
        raise HTTPException(status_code=500, detail="Failed to update database")


