from fastapi import APIRouter, Depends
from src.schemas.sample import SampleRequest, SampleResponse
from src.dependencies.common import get_request_id
from src.services.sample_service import get_sample_service, create_sample_service

import logging

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/sample/{id}")
def get_sample(id: int, request_id: str = Depends(get_request_id)):
    logger.info(f"GET sample called with id={id}")
    return get_sample_service(id, request_id)


@router.post("/sample", response_model=SampleResponse)
def create_sample(data: SampleRequest, request_id: str = Depends(get_request_id)):
    logger.info(f"POST sample called with name={data.name}, age={data.age}")
    return create_sample_service(data, request_id)