import pandas as pd


def get_new_issues(
    mom_df: pd.DataFrame
) -> pd.DataFrame:

    return (
        mom_df[
            mom_df["mom_status"] == "↑ New"
        ]
        .sort_values(
            "count_change",
            ascending=False
        )
    )


def get_occurrence_pattern(
    monthly_df: pd.DataFrame,
    group_columns: list[str]
) -> pd.DataFrame:

    return (
        monthly_df
        .groupby(group_columns)
        .agg(
            months_observed=("Year_Month", "nunique"),
            observed_months=("Year_Month", list),
            total_occurrences=("occurrence_count", "sum")
        )
        .reset_index()
    )


def get_recurring(
    occurrence_df: pd.DataFrame,
    min_months: int = 2
) -> pd.DataFrame:

    return (
        occurrence_df[
            occurrence_df["months_observed"] >= min_months
        ]
        .sort_values(
            ["months_observed", "total_occurrences"],
            ascending=[False, False]
        )
    )

def get_disappeared_issues(
    mom_df: pd.DataFrame
) -> pd.DataFrame:

    return (
        mom_df[
            mom_df["mom_status"] == "↓ Disappeared"
        ]
        .sort_values(
            "count_change"
        )
    )