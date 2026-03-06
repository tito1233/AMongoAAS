import os
import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session

from config import PASSWORD, USER
from deployment_postgers import engine
from deployment_postgers.db_crator import TabledDeployment


def build_connection_string(deployment_id: str, header_username: str):
    try:
        valid_id = uuid.UUID(deployment_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="need to be uuid")

    with Session(engine) as session:
        deployment = session.get(TabledDeployment, valid_id)

        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")

        if deployment.username != header_username:
            raise HTTPException(status_code=403, detail="admin shoud much hedar username")

        mongo_host = os.getenv("MONGO_HOST", "localhost")
        connection_str = f"mongodb://{USER}:{PASSWORD}@{mongo_host}:27017/{deployment.db_name}?authSource=admin"
        return {"connection_string": connection_str}