from pydantic import BaseModel

class SampleRequest(BaseModel):
    name: str
    age: int

class SampleResponse(BaseModel):
    message: str
    request_id: str