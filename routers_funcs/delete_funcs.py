import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from pymongo import MongoClient

from config import URI
from deployment_postgers import engine
from deployment_postgers.db_crator import TabledDeployment, Status


def delete_infrastructure_db(db_name: str):
    client = MongoClient(URI, serverSelectionTimeoutMS=5000)
    try:
        client.drop_database(db_name)
    except Exception:
        raise HTTPException(status_code=500, detail="delete failed")


def execute_deployment_deletion(deployment_id: uuid.UUID, header_username: str):
    with Session(engine) as session:
        deployment = session.get(TabledDeployment, deployment_id)

        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")

        if deployment.username != header_username:
            raise HTTPException(status_code=403, detail="usernme need to be same as admin(the user how createsdd")

        if deployment.status == Status.DELETED:
            return

        try:
            delete_infrastructure_db(str(deployment.db_name))
            deployment.status = Status.DELETED
            session.commit()
        except Exception:
            session.rollback()
            raise HTTPException(status_code=500, detail="update error")
