from typing import Optional
from pydantic import BaseModel, Field

class SafetyClassification(BaseModel):
    Id:int=Field(
        description="Unique ID of the feedback record."
    )
    is_safety_issue:bool=Field(
        description="Whether the feedback represents a potential safety or security issue."
    )
    theme:Optional[str]=Field(
        default=None,
        description=("The primary safety theme. Must be one of the predefined "
            "themes or 'OTHER'. Null when is_safety_issue is false.")
    )
    emerging_theme:Optional[str]=Field(
        default=None,
        description=(
            "A concise name for a new or emerging safety theme when "
            "theme is 'OTHER'. Otherwise null."
        )
    )
    confidence:float=Field(
        ge=0,le=1,
        description=(
            "Confidence in the classification, represented as a value "
            "between 0 and 1."
        )
    )
    reason:str=Field(
        description=(
            "A concise explanation based on evidence in the user feedback."
        )
    )