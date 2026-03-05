import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session

from deployment_postgers import engine
from deployment_postgers.db_crator import TabledDeployment


def find_deployment(deployment_id: uuid.uuid4()):
    with Session(engine) as session:
        deployment = session.get(TabledDeployment, deployment_id)
        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")
        return deployment

def deployment_data(deployment: TabledDeployment):
    return {"id": deployment.id,"db_name": deployment.db_name,
        "status": deployment.status.value,"creation_time": deployment.creation_time}
