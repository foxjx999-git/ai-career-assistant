from pydantic import BaseModel

class LearningEvaluateRequest(BaseModel):
    input_text: str

class LearningEvaluateResponse(BaseModel):
    id: int
    input_text: str
    progress: str
    skills: str
    gaps: str
    next_tasks: str

class LearningRecordResponse(BaseModel):
    id: int
    input_text: str
    progress: str
    skills: str
    gaps: str
    next_tasks: str
    created_at: str | None

class LearningSummaryResponse(BaseModel):
    summary: str
    strengths: str
    weaknesses: str
    next_plan: str
    portfolio_advice: str