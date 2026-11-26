from fastapi import FastAPI, UploadFile, File
from io import BytesIO
import pandas as pd
from pydantic import BaseModel

from analytics.classify_data import run_classification
from analytics.qa_agent import ask_agent
from analytics.analysis_pipeline import (
    run_analysis_pipeline,
    build_api_response
)
from analytics.agent_context import set_safety_data


class FeedbackRequest(BaseModel):
    ids: list[int]


class QARequest(BaseModel):
    question: str


app = FastAPI(
    title="Safety Insights API",
    description="API for Trust & Safety feedback analysis",
    version="1.0.0"
)


# --------------------------------------------------
# Basic endpoint
# --------------------------------------------------

@app.get("/")
def root():

    return {
        "message": "Safety Insights API is running"
    }


# --------------------------------------------------
# Upload and analyze CSV
# --------------------------------------------------

@app.post("/analysis/upload")
def upload_csv(file: UploadFile = File(...)):

    contents = file.file.read()

    df = pd.read_csv(
        BytesIO(contents),
        encoding="cp1252"
    )

    classified_df = run_classification(df)

    analysis = run_analysis_pipeline(
        df,
        classified_df
    )

    safety_df = analysis["safety_df"]

    # Store current safety data for the QA agent
    set_safety_data(safety_df)

    return build_api_response(
        analysis=analysis,
        filename=file.filename,
        total_feedback=len(df),
        classified_feedback=len(classified_df)
    )


# --------------------------------------------------
# Q&A Agent
# --------------------------------------------------

@app.post("/qa")
def ask_question(request: QARequest):

    response = ask_agent(
        request.question
    )

    return {
        "answer": response.content
    }