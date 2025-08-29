from pydantic import BaseModel
from typing import List

class RegisterResponse(BaseModel):
    message: str
    cuil: str

class RecognizeResponse(BaseModel):
    matches: List[str]
