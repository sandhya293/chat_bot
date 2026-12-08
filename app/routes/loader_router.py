from fastapi import APIRouter
from app.database import get_db
from fastapi import Depends
from app.schemas.schemas import ProjectUserRequest
from sqlalchemy.orm import session
from app.services.loader_actions import load_store_and_response

router = APIRouter(prefix="/loader", tags=["loader"])


# user will input data and and rag implementation will be dome
#api request payload : user query, documenttype , document path, user id,
@router.post("/project_chat")
def document_chat(request: ProjectUserRequest, db: session = Depends(get_db)):
    return load_store_and_response(
        file_path=request.file_path,
        file_type=request.file_type,
        user_id=request.user_id,
        user_query=request.user_query,
        project_id = request.project_id,
        db = db
    )