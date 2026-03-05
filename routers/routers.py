from fastapi import APIRouter
from routers.create_deployment_funcs import check_min_username_length, check_if_username_has_number, \
    change_username_if_needed, save_deployment_to_db
from routers.get_deployment_funcs import find_deployment, deployment_data

router = APIRouter(prefix="/deployments")

@router.post("/")
def create_deployments(name_of_db:str, username:str):
    check_min_username_length(username)
    check_if_username_has_number(username)
    change_username_if_needed(name_of_db, username)
    new_id = save_deployment_to_db(name_of_db, username)
    return {"id": new_id}

@router.get("/{deployment_id}")
def get_deployment_details(deployment_id: str):
    deployment = find_deployment(deployment_id)
    return deployment_data(deployment)