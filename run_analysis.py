import pandas as pd

from config import BASE_DIR

from analytics.qualitative_analysis import (
    analysis_runner,
    overall_theme_counts,
    product_theme_counts,
    product_feature_theme_counts,
    monthly_theme_counts,
    monthly_product_theme_counts,
    monthly_product_feature_theme_counts,
    calculate_mom,
    emerging_theme_counts
)

from analytics.insights import (
    get_new_issues,
    get_occurrence_pattern,
    get_recurring,
    get_disappeared_issues
)


original_df = pd.read_csv(
    BASE_DIR / "Data" / "trust_safety_data.csv",
    encoding="cp1252"
)

classified_df = pd.read_csv(
    BASE_DIR / "Data" / "classified_feedback.csv"
)

safety_df = analysis_runner(
    classified_df,
    original_df
)

print("Original rows:", len(original_df))
print("Classified rows:", len(classified_df))
print("Safety rows:", len(safety_df))


# -----------------------------
# Monthly analysis
# -----------------------------

monthly_themes = monthly_theme_counts(safety_df)

monthly_products = monthly_product_theme_counts(
    safety_df
)

monthly_product_features = (
    monthly_product_feature_theme_counts(
        safety_df
    )
)


# -----------------------------
# MoM analysis
# -----------------------------

mom_theme = calculate_mom(
    monthly_themes,
    ["llm_theme"]
)

mom_product_theme = calculate_mom(
    monthly_products,
    ["Product_Name", "llm_theme"]
)

mom_product_feature_theme = calculate_mom(
    monthly_product_features,
    [
        "Product_Name",
        "Feature_Type",
        "llm_theme"
    ]
)


# -----------------------------
# Insights
# -----------------------------

new_issues = get_new_issues(
    mom_product_feature_theme
)

disappeared_issues = get_disappeared_issues(
    mom_product_feature_theme
)

occurrence = get_occurrence_pattern(
    monthly_product_features,
    [
        "Product_Name",
        "Feature_Type",
        "llm_theme"
    ]
)

recurring = get_recurring(
    occurrence
)


# -----------------------------
# Display
# -----------------------------

print("\n===== MOM: PRODUCT + THEME =====")
print(
    mom_product_theme.to_string(index=False)
)

print("\n===== NEW ISSUES =====")
print(
    new_issues.to_string(index=False)
)

print("\n===== DISAPPEARED ISSUES =====")
print(
    disappeared_issues.to_string(index=False)
)

print("\n===== RECURRING ISSUES =====")
print(
    recurring.to_string(index=False)
)