from pydantic import BaseModel, Field

class EmployeeInput(BaseModel):
    city: str
    city_development_index: float = Field(..., ge=0, le=1)
    gender: str
    relevent_experience: str
    enrolled_university: str
    education_level: str
    major_discipline: str
    experience: str
    company_size: str
    company_type: str
    last_new_job: str
    training_hours: int = Field(..., ge=0)
    enrollee_id: int