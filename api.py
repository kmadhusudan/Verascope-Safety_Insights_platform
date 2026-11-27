
from io import BytesIO

import pandas as pd

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from analytics.data_quality import validate_dataset
from analytics.classify_data import run_classification
from analytics.qa_agent import ask_agent
from analytics.analysis_pipeline import (
    run_analysis_pipeline,
    build_api_response
)
from analytics.agent_context import set_safety_data


# --------------------------------------------------
# APPLICATION STATE
# --------------------------------------------------

# Single active dataset for the current application process.
_uploaded_df = None
_uploaded_filename = None
_analysis_ready = False


# --------------------------------------------------
# REQUEST SCHEMAS
# --------------------------------------------------

class QARequest(BaseModel):
    question: str


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="Safety Insights API",
    description="API for Trust & Safety feedback analysis",
    version="2.0.0"
)


# --------------------------------------------------
# ROOT ENDPOINT
# --------------------------------------------------

@app.get("/")
def root():

    return {
        "message": "Safety Insights API is running",
        "version": "2.0.0"
    }


# --------------------------------------------------
# ENDPOINT 1: UPLOAD AND VALIDATE DATASET
# --------------------------------------------------

@app.post("/datasets/upload")
async def upload_dataset(file: UploadFile = File(...)):

    global _uploaded_df
    global _uploaded_filename
    global _analysis_ready

    # 1. Validate filename
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing."
        )

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported."
        )

    # 2. Read uploaded file
    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    # 3. Convert CSV into DataFrame
    try:
        df = pd.read_csv(
            BytesIO(contents),
            encoding="cp1252"
        )

    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to read CSV: {str(exc)}"
        )

    # 4. Run data-quality validation
    quality_report = validate_dataset(df)

    # 5. Reject invalid datasets
    if not quality_report["ready_for_analysis"]:

        raise HTTPException(
            status_code=422,
            detail={
                "message": "Dataset validation failed.",
                "data_quality_report": quality_report
            }
        )

    # 6. Set the active dataset
    _uploaded_df = df
    _uploaded_filename = file.filename

    # A new upload requires a fresh analysis.
    _analysis_ready = False

    return {
        "message": "Dataset uploaded and validated successfully.",
        "filename": _uploaded_filename,
        "total_records": len(df),
        "quality_status": quality_report["quality_status"],
        "ready_for_analysis": True,
        "data_quality_report": quality_report
    }


# --------------------------------------------------
# ENDPOINT 2: CLASSIFICATION AND ANALYTICS
# --------------------------------------------------

@app.post("/analysis/run")
def run_analysis():

    global _analysis_ready

    # 1. Check whether a dataset has been uploaded
    if _uploaded_df is None:

        raise HTTPException(
            status_code=400,
            detail="Please upload a dataset first."
        )

    # Prevent Q&A from using stale results while
    # a new analysis is running.
    _analysis_ready = False

    try:

        # 2. Run LLM classification
        classified_df = run_classification(
            _uploaded_df
        )

        # 3. Run existing analytics pipeline
        analysis = run_analysis_pipeline(
            _uploaded_df,
            classified_df
        )

        # 4. Extract safety feedback
        safety_df = analysis["safety_df"]

        # 5. Update context for the existing Q&A agent
        set_safety_data(safety_df)

        # 6. Build the existing API response
        response = build_api_response(
            analysis=analysis,
            filename=_uploaded_filename,
            total_feedback=len(_uploaded_df),
            classified_feedback=len(classified_df)
        )

        # 7. Mark analysis as completed
        _analysis_ready = True

        # 8. Return results
        if isinstance(response, dict):
            response["analysis_status"] = "completed"
            response["filename"] = _uploaded_filename

        return response

    except Exception as exc:

        _analysis_ready = False

        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(exc)}"
        )


# --------------------------------------------------
# ENDPOINT 3: QUESTION ANSWERING
# --------------------------------------------------

@app.post("/qa")
def ask_question(request: QARequest):

    # 1. Check whether a dataset was uploaded
    if _uploaded_df is None:

        raise HTTPException(
            status_code=400,
            detail="Please upload a dataset first."
        )

    # 2. Check whether analysis has been completed
    if not _analysis_ready:

        raise HTTPException(
            status_code=400,
            detail="Please run analysis before asking questions."
        )

    # 3. Validate question
    if not request.question.strip():

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # 4. Invoke existing Q&A agent
    try:

        response = ask_agent(
            request.question
        )

        return {
            "question": request.question,
            "answer": response.content,
            "status": "success"
        }

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail=f"Question answering failed: {str(exc)}"
        )
