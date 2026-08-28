import pandas as pd
from config import BASE_DIR
from analytics.insights import get_occurrence_pattern, get_new_issues, get_recurring,get_disappeared_issues
from analytics.qualitative_analysis import (
overall_theme_counts, monthly_theme_counts,get_feedback_by_ids,
product_theme_counts,product_feature_theme_counts,monthly_product_theme_counts,monthly_product_feature_theme_counts, calculate_mom
)
#data=pd.read_csv(BASE_DIR / "Data" / "classified_feedback.csv", encoding="cp1252")

def get_overall_theme_analysis(
        safety_df:pd.DataFrame)->pd.DataFrame:
    return overall_theme_counts(safety_df)

def get_historical_theme_analysis(
        safety_df:pd.DataFrame)->pd.DataFrame:
    monthly_df=monthly_theme_counts(safety_df)
    return get_occurrence_pattern(monthly_df,["llm_theme"])

def get_product_theme_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return product_theme_counts(safety_df)

def get_product_feature_theme_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return product_feature_theme_counts(safety_df)

def get_historical_product_theme_analysis(
        safety_df:pd.DataFrame)->pd.DataFrame:
    monthly_df=monthly_product_theme_counts(safety_df)
    return get_occurrence_pattern(monthly_df,["Product_Name","llm_theme"])
def get_historical_product_feature_theme_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_feature_theme_counts(
        safety_df
    )

    return get_occurrence_pattern(
        monthly_df,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )

# --------------------------------------------------
# MOM / TREND ANALYSIS
# --------------------------------------------------

def get_theme_mom(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_theme_counts(
        safety_df
    )

    return calculate_mom(
        monthly_df,
        ["llm_theme"]
    )


def get_product_theme_mom(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_theme_counts(
        safety_df
    )

    return calculate_mom(
        monthly_df,
        ["Product_Name", "llm_theme"]
    )


def get_product_feature_theme_mom(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_feature_theme_counts(
        safety_df
    )

    return calculate_mom(
        monthly_df,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )


def get_new_issue_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_feature_theme_counts(
        safety_df
    )

    mom_df = calculate_mom(
        monthly_df,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )

    return get_new_issues(mom_df)

def get_recurring_issue_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_feature_theme_counts(
        safety_df
    )

    occurrence_df = get_occurrence_pattern(
        monthly_df,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )

    return get_recurring(
        occurrence_df
    )

def get_disappeared_issue_analysis(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    monthly_df = monthly_product_feature_theme_counts(
        safety_df
    )

    mom_df = calculate_mom(
        monthly_df,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )

    return get_disappeared_issues(
        mom_df
    )

def get_feedback_evidence(
    safety_df: pd.DataFrame,
    ids: list[int]
) -> pd.DataFrame:

    return get_feedback_by_ids(
        safety_df,
        ids
    )
