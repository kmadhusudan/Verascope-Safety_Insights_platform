from fastapi import FastAPI,UploadFile,File
from io import BytesIO
import pandas as pd
from pydantic import BaseModel
from analytics.classify_data import run_classification
from analytics.tools import get_historical_theme_analysis

from config import BASE_DIR
from analytics.analysis_pipeline import run_analysis_pipeline, build_api_response
from analytics.agent_context import set_safety_data
from analytics.qualitative_analysis import (
    analysis_runner,
    overall_theme_counts,
    product_theme_counts,
    product_feature_theme_counts,
    monthly_theme_counts,
    monthly_product_theme_counts,
    monthly_product_feature_theme_counts,
    calculate_mom, get_feedback_by_ids
)

from analytics.insights import (
    get_new_issues,
    get_occurrence_pattern,
    get_recurring, get_disappeared_issues
)
from analytics.agent_context import set_safety_data, get_safety_data

class FeedbackRequest(BaseModel):
    ids: list[int]

class QARequest(BaseModel):
    question:str

app = FastAPI(
    title="Safety Insights API",
    description="API for Trust & Safety feedback analysis",
    version="1.0.0"
)


# --------------------------------------------------
# Load data
# --------------------------------------------------
#
# original_df = pd.read_csv(
#     BASE_DIR / "Data" / "trust_safety_data.csv",
#     encoding="cp1252"
# )
#
# classified_df = pd.read_csv(
#     BASE_DIR / "Data" / "classified_feedback.csv"
# )
#
#
# # --------------------------------------------------
# # Prepare safety data
# # --------------------------------------------------
#
# safety_df = analysis_runner(
#     classified_df,
#     original_df
# )
#
# monthly_theme = monthly_theme_counts(safety_df)
#
# monthly_product_theme = monthly_product_theme_counts(
#     safety_df
# )
#
# monthly_product_feature_theme = (
#     monthly_product_feature_theme_counts(safety_df)
# )
#
# mom_theme = calculate_mom(
#     monthly_theme,
#     ["llm_theme"]
# )
#
# mom_product_theme = calculate_mom(
#     monthly_product_theme,
#     ["Product_Name", "llm_theme"]
# )
# mom_product_feature_theme=calculate_mom(monthly_product_feature_theme,["Product_Name",
#         "Feature_Type",
#         "llm_theme"])
#
# theme_occurrence = get_occurrence_pattern(
#     monthly_theme,
#     ["llm_theme"]
# )
#
# product_theme_occurrence = get_occurrence_pattern(
#     monthly_product_theme,
#     ["Product_Name", "llm_theme"]
# )
# product_feature_theme_occurrence=get_occurrence_pattern(monthly_product_feature_theme,[ "Product_Name",
#         "Feature_Type",
#         "llm_theme"])
# --------------------------------------------------
# Basic endpoint
# --------------------------------------------------

@app.get("/")
def root():

    return {
        "message": "Safety Insights API is running"
    }


# @app.get("/health")
# def health():
#
#     return {
#         "status": "healthy",
#         "total_feedback": len(original_df),
#         "classified_feedback": len(classified_df),
#         "safety_feedback": len(safety_df)
#     }

@app.post("/analysis/upload")
def upload_csv(file:UploadFile=File(...)):
    contents=file.file.read()
    df=pd.read_csv(
        BytesIO(contents),
        encoding="cp1252"
    )
    classified_df = run_classification(df)
    analysis=run_analysis_pipeline(df,classified_df)
    safety_df=analysis["safety_df"]
    set_safety_data(safety_df)
    return build_api_response(
        analysis=analysis,
        filename=file.filename,
        total_feedback=len(df),
        classified_feedback=len(classified_df)
    )

@app.post("/qa")
def ask_question(request: QARequest):
    safety_df=get_safety_data()
    result=get_historical_theme_analysis(safety_df)
    return {
        "question":request.question,
        "result":result.to_dict(
            orient="records"
        )
    }


# @app.get("/analysis/themes")
# def get_themes():
#     result = overall_theme_counts(safety_df)
#     return result.to_dict(orient="records")
#
# @app.get("/analysis/products")
# def get_product_theme():
#     result=product_theme_counts(safety_df)
#     return result.to_dict(orient="records")
#
# @app.get("/analysis/features")
# def get_product_feature_theme():
#     result=product_feature_theme_counts(safety_df)
#     return result.to_dict(orient="records")
#
# @app.get("/analysis/monthly/themes")
# def get_monthly_themes():
#     return monthly_theme.to_dict(orient="records")
#
# @app.get("/analysis/monthly/products")
# def get_monthly_products():
#     return monthly_product_theme.to_dict(orient="records")
#
# @app.get("/analysis/monthly/features")
# def get_monthly_features():
#
#     return monthly_product_feature_theme.to_dict(orient="records")
#
# @app.get("/analysis/mom/themes")
# def get_mom_themes():
#     return mom_theme.to_dict(
#         orient="records"
#     )
#
# @app.get("/analysis/mom/products")
# def get_mom_product_themes():
#     return mom_product_theme.to_dict(
#         orient="records"
#     )
#
# @app.get("/analysis/mom/features")
# def get_mom_product_feature_themes():
#     return mom_product_feature_theme.to_dict(
#         orient="records"
#     )
#
# @app.get("/analysis/insights/new")
# def get_new_issue_insights():
#
#     result = get_new_issues(
#         mom_product_feature_theme
#     )
#
#     return result.to_dict(
#         orient="records"
#     )
# @app.get("/analysis/insights/recurring/themes")
# def get_recurring_theme_insights():
#     result = get_recurring(
#         theme_occurrence
#     )
#
#     return result.to_dict(
#         orient="records"
#     )
#
# @app.get("/analysis/insights/recurring/products")
# def get_recurring_product_insights():
#     result = get_recurring(
#         product_theme_occurrence
#     )
#
#     return result.to_dict(
#         orient="records"
#     )
#
# @app.get("/analysis/insights/recurring/features")
# def get_recurring_feature_insights():
#     result = get_recurring(
#         product_feature_theme_occurrence
#     )
#
#     return result.to_dict(
#         orient="records"
#     )
# @app.get("/analysis/insights/disappeared")
# def get_disappeared_issues_insights():
#     result=get_disappeared_issues(mom_product_feature_theme)
#     return result.to_dict(
#         orient="records"
#     )
# @app.post("/analysis/feedback")
# def get_detailed_feedback_result(request: FeedbackRequest):
#     result=get_feedback_by_ids(safety_df,request.ids)
#     return result.to_dict(orient="records")
#
#

