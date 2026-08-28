import pandas as pd


_current_safety_df = None


def set_safety_data(
    safety_df: pd.DataFrame
):
    global _current_safety_df

    _current_safety_df = safety_df


def get_safety_data() -> pd.DataFrame:

    if _current_safety_df is None:
        raise ValueError(
            "Safety data has not been loaded."
        )

    return _current_safety_df