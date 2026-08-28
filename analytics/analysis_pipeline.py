from config import BASE_DIR
import pandas as pd

from analytics.qualitative_analysis import (
    analysis_runner,
    monthly_theme_counts,
    monthly_product_theme_counts,
    monthly_product_feature_theme_counts,
    calculate_mom
)

from analytics.insights import (
    get_occurrence_pattern,
    get_new_issues,
    get_recurring,
    get_disappeared_issues
)


def run_analysis_pipeline(
    original_df: pd.DataFrame,
    classified_df: pd.DataFrame
):

    # -----------------------------------------
    # 1. Create safety dataframe
    # -----------------------------------------

    safety_df = analysis_runner(
        classified_df,
        original_df
    )

    # -----------------------------------------
    # 2. Monthly analysis
    # -----------------------------------------

    monthly_theme = monthly_theme_counts(
        safety_df
    )

    monthly_product_theme = monthly_product_theme_counts(
        safety_df
    )

    monthly_product_feature_theme = (
        monthly_product_feature_theme_counts(
            safety_df
        )
    )

    # -----------------------------------------
    # 3. Month-over-month analysis
    # -----------------------------------------

    mom_theme = calculate_mom(
        monthly_theme,
        ["llm_theme"]
    )

    mom_product_theme = calculate_mom(
        monthly_product_theme,
        ["Product_Name", "llm_theme"]
    )

    mom_product_feature_theme = calculate_mom(
        monthly_product_feature_theme,
        [
            "Product_Name",
            "Feature_Type",
            "llm_theme"
        ]
    )

    # -----------------------------------------
    # 4. Historical occurrence patterns
    # -----------------------------------------

    theme_occurrence = get_occurrence_pattern(
        monthly_theme,
        ["llm_theme"]
    )

    product_theme_occurrence = get_occurrence_pattern(
        monthly_product_theme,
        ["Product_Name", "llm_theme"]
    )

    product_feature_theme_occurrence = (
        get_occurrence_pattern(
            monthly_product_feature_theme,
            [
                "Product_Name",
                "Feature_Type",
                "llm_theme"
            ]
        )
    )

    # -----------------------------------------
    # 5. Insights
    # -----------------------------------------

    new_issues = get_new_issues(
        mom_product_feature_theme
    )

    disappeared_issues = get_disappeared_issues(
        mom_product_feature_theme
    )

    recurring_themes = get_recurring(
        theme_occurrence
    )

    recurring_products = get_recurring(
        product_theme_occurrence
    )

    recurring_features = get_recurring(
        product_feature_theme_occurrence
    )

    # -----------------------------------------
    # 6. Return everything
    # -----------------------------------------

    return {
        "safety_df": safety_df,

        "monthly_theme": monthly_theme,
        "monthly_product_theme": monthly_product_theme,
        "monthly_product_feature_theme":
            monthly_product_feature_theme,

        "mom_theme": mom_theme,
        "mom_product_theme": mom_product_theme,
        "mom_product_feature_theme":
            mom_product_feature_theme,

        "theme_occurrence": theme_occurrence,
        "product_theme_occurrence":
            product_theme_occurrence,
        "product_feature_theme_occurrence":
            product_feature_theme_occurrence,

        "new_issues": new_issues,
        "disappeared_issues": disappeared_issues,

        "recurring_themes": recurring_themes,
        "recurring_products": recurring_products,
        "recurring_features": recurring_features
    }

def build_api_response(
        analysis: dict,
        filename: str,
        total_feedback: int,
        classified_feedback: int
):
    return {
        "summary": {
            "filename": filename,
            "total_feedback": total_feedback,
            "classified_feedback": classified_feedback,
            "safety_feedback": len(
                analysis["safety_df"]
            )
        },

        "themes": (
            analysis["theme_occurrence"]
            .to_dict(orient="records")
        ),

        "monthly": {
            "themes": (
                analysis["monthly_theme"]
                .to_dict(orient="records")
            ),

            "products": (
                analysis["monthly_product_theme"]
                .to_dict(orient="records")
            ),

            "features": (
                analysis["monthly_product_feature_theme"]
                .to_dict(orient="records")
            )
        },

        "mom": {
            "themes": (
                analysis["mom_theme"]
                .to_dict(orient="records")
            ),

            "products": (
                analysis["mom_product_theme"]
                .to_dict(orient="records")
            ),

            "features": (
                analysis["mom_product_feature_theme"]
                .to_dict(orient="records")
            )
        },

        "insights": {
            "new": (
                analysis["new_issues"]
                .to_dict(orient="records")
            ),

            "disappeared": (
                analysis["disappeared_issues"]
                .to_dict(orient="records")
            ),

            "recurring": {
                "themes": (
                    analysis["recurring_themes"]
                    .to_dict(orient="records")
                ),

                "products": (
                    analysis["recurring_products"]
                    .to_dict(orient="records")
                ),

                "features": (
                    analysis["recurring_features"]
                    .to_dict(orient="records")
                )
            }
        }
    }


# original_df= pd.read_csv(
#     BASE_DIR / "Data" / "trust_safety_data.csv", encoding="cp1252"
# )
# classified_df = pd.read_csv(
#     BASE_DIR / "Data" / "classified_feedback.csv",encoding="cp1252"
# )
#
# analysis=run_analysis_pipeline(original_df,classified_df)
# print(analysis)