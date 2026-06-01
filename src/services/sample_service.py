from src.schemas.sample import SampleRequest
from src.repositories.sample_repo import get_sample_from_repo, create_sample_in_repo


def get_sample_service(id: int, request_id: str):
    repo_data = get_sample_from_repo(id)

    return {
        "message": f"Sample ID is {repo_data['id']}",
        "request_id": request_id
    }


def create_sample_service(data: SampleRequest, request_id: str):
    saved_data = create_sample_in_repo(data.dict())

    return {
        "message": f"Hello {saved_data['name']}, age {saved_data['age']}",
        "request_id": request_id
    }