from pydantic import BaseModel, Field

class GenerateRequest(BaseModel):
    ticker: str = Field(..., min_length=1, max_length=12)

class GenerateResponse(BaseModel):
    run_id: str

class StatusResponse(BaseModel):
    run_id: str
    ticker: str
    status: str
    progress: int
    error: str | None
