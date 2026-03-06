import uuid
from fastapi import APIRouter, Header, status, Response
from sqlalchemy.orm import Session


from routers_funcs.delete_funcs import execute_deployment_deletion

from deployment_postgers import engine
from routers_funcs.create_deployment_funcs import check_min_username_length, check_if_username_has_number, \
    change_username_if_needed, save_deployment_to_db
from routers_funcs.create_mongo_db import create_mongo_db
from routers_funcs.get_connection_funcs import build_connection_string
from routers_funcs.get_deployment_funcs import find_deployment, deployment_data
from routers_funcs.update_db_name_funcs import validate_uuid_format, get_deployment, name_changer, check_update_prefix

router = APIRouter(prefix="/deployments")

@router.post("/")
def create_deployments(name_of_db:str, username:str):
    check_min_username_length(username)
    check_if_username_has_number(username)
    change_username_if_needed(name_of_db, username)
    create_mongo_db(name_of_db)
    new_id = save_deployment_to_db(name_of_db, username)
    return {"id": new_id}

@router.get("/{deployment_id}")
def get_deployment_details(deployment_id: uuid.UUID):
    deployment = find_deployment(deployment_id)
    return deployment_data(deployment)

@router.put("/{deployment_id}")
def update_deployment(deployment_id: str ,new_db_name: str):
    valid_id = validate_uuid_format(deployment_id)
    with Session(engine) as session:
        deployment = get_deployment(session, valid_id)
        check_update_prefix(new_db_name, deployment.username)
        name_changer(session, deployment, new_db_name)
        return {"id": deployment.id}

@router.delete("/{deployment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_deployment(deployment_id: str ,username: str = Header()):
    valid_id = validate_uuid_format(deployment_id)
    execute_deployment_deletion(valid_id, username)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.get("/connection_string/{deployment_id}")
def get_connection_string(deployment_id: str ,username: str = Header(...)):
    return build_connection_string(deployment_id, username)
