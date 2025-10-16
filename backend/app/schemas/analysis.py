from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional

class AnalysisRequest(BaseModel):
    image_path: str = Field(..., min_length=1)

    @field_validator('image_path')
    @classmethod
    def validate_image_path(cls, v):
        if not v.startswith('/'):
            raise ValueError('Image path must start with /')
        if '..' in v:
            raise ValueError('Invalid path: contains ..')
        
        valid_extensions = (
            '.jpg', '.jpeg', '.png', '.gif', '.bmp',
            '.webp', '.tiff', '.tif', '.svg', '.ico',
            '.heic', '.heif', '.avif', '.jxl'
        )
        if not v.lower().endswith(valid_extensions):
            raise ValueError(f'Invalid file extension. Supported: {", ".join(valid_extensions)}')
        
        return v

class EstimatedData(BaseModel):
    class_: Optional[int] = Field(None, alias="class")
    confidence: Optional[float] = None

    model_config = {"populate_by_name": True}

class AnalysisResponse(BaseModel):
    success: bool
    message: str
    estimated_data: EstimatedData

class AnalysisLogCreate(BaseModel):
    image_path: str
    success: bool
    message: str
    class_: Optional[int] = None
    confidence: Optional[float] = None
    request_timestamp: datetime
    response_timestamp: datetime