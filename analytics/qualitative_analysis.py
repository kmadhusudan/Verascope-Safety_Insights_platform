
import pandas as pd
import numpy as np
def overall_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    return (
        safety_df
        .groupby("llm_theme")["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            "occurrence_count",
            ascending=False
        )
    )

def product_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return (
        safety_df
        .groupby(
            ["Product_Name", "llm_theme"]
        )["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            "occurrence_count",
            ascending=False
        )
    )

def product_feature_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return (
        safety_df
        .groupby(
            [
                "Product_Name",
                "Feature_Type",
                "llm_theme"
            ]
        )["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            "occurrence_count",
            ascending=False
        )
    )

def analysis_runner(
    classified_df: pd.DataFrame,
    original_df: pd.DataFrame
) -> pd.DataFrame:

    analysis_df = pd.merge(
        classified_df,
        original_df,
        on="Id",
        how="inner"
    )

    safety_df = analysis_df[
        analysis_df["llm_is_safety"] == True
    ].copy()

    safety_df["Year_Month"]=(pd.to_datetime(safety_df["Date"]).dt.to_period("M").astype(str))
    safety_df = safety_df[
        [
            "Id",
            "Date",
            "Year_Month",
            "Product_Name",
            "Feature_Type",
            "User_Comment",
            "llm_is_safety",
            "llm_theme",
            "llm_emerging_theme",
            "llm_confidence",
            "llm_reason"
        ]
    ]

    return safety_df

def monthly_theme_counts(safety_df: pd.DataFrame) -> pd.DataFrame:
    return (
        safety_df
        .groupby(
            ["Year_Month", "llm_theme"]
        )["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            ["Year_Month", "occurrence_count"],
            ascending=[True, False]
        )
    )

def monthly_product_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return (
        safety_df
        .groupby(
            [
                "Year_Month",
                "Product_Name",
                "llm_theme"
            ]
        )
        .agg(
            occurrence_count=("Id","nunique"),
            ids=("Id",list)
         )
        .reset_index()
        .sort_values(
            [
                "Year_Month",
                "occurrence_count"
            ],
            ascending=[True, False]
        )
    )

def monthly_product_feature_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:
    return (
        safety_df
        .groupby(
            [
                "Year_Month",
                "Product_Name",
                "Feature_Type",
                "llm_theme"
            ]
        )["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            [
                "Year_Month",
                "occurrence_count"
            ],
            ascending=[True, False]
        )
    )

def calculate_mom(
        monthly_df:pd.DataFrame,
        group_columns:list[str]
)->pd.DataFrame:
    months=sorted(
        monthly_df["Year_Month"].unique()
    )
    if len(months)<2:
        raise ValueError(
            "At least two months are required for MOM analysis"
        )
    previous_month=months[-2]
    current_month=months[-1]
    mom=(monthly_df.pivot_table(
        index=group_columns,
        columns="Year_Month",
        values="occurrence_count",
        fill_value=0
    ).reset_index()
    )
    mom["previous_month"] = previous_month
    mom["current_month"] = current_month
    mom[previous_month] = (
        mom[previous_month].astype(int)
    )

    mom[current_month] = (
        mom[current_month].astype(int)
    )

    mom["count_change"] = (
            mom[current_month]
            - mom[previous_month]
    )

    mom["percentage_change"] = np.where(
        mom[previous_month] == 0,
        np.nan,
        (
                (
                        mom[current_month]
                        - mom[previous_month]
                )
                / mom[previous_month]
                * 100
        )
    )
    mom["percentage_change"] = mom["percentage_change"].astype(object)

    mom.loc[
        mom["percentage_change"].isna(),
        "percentage_change"
    ] = None

    def get_mom_status(row):

        previous = row[previous_month]
        current = row[current_month]

        if previous == 0 and current > 0:
            return "↑ New"

        if previous > 0 and current == 0:
            return "↓ Disappeared"

        if current > previous:
            return "↑ Increased"

        if current < previous:
            return "↓ Decreased"

        return "→ No change"

    mom["mom_status"] = mom.apply(
        get_mom_status,
        axis=1
    )

    mom["percentage_display"] = (
        mom["percentage_change"]
        .apply(
            lambda x:
            f"{x:.2f}%"
            if pd.notna(x)
            else "—"
        )
    )

    return mom

def emerging_theme_counts(
    safety_df: pd.DataFrame
) -> pd.DataFrame:

    return (
        safety_df[
            safety_df["llm_theme"] == "OTHER"
        ]
        .groupby("llm_emerging_theme")["Id"]
        .nunique()
        .reset_index(name="occurrence_count")
        .sort_values(
            "occurrence_count",
            ascending=False
        )
    )

def get_feedback_by_ids(
    safety_df: pd.DataFrame,
    ids: list[int]
) -> pd.DataFrame:

    result = safety_df[
        safety_df["Id"].isin(ids)
    ].copy()

    result = result.replace(
        {pd.NA: None}
    )

    result = result.where(
        pd.notna(result),
        None
    )

    return result






