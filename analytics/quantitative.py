from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
import pandas as pd
pd.set_option("display.max_columns", None)
def load_feedback_data(file_path):
    df=pd.read_csv(file_path, encoding="cp1252")
    df["Date"]=pd.to_datetime(df["Date"], errors="coerce")
    return df

def inspect_data(df:pd.DataFrame):
    print("\n======= Data Quality Check=======")
    print("\nShape:")
    print(df.shape)
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nUnique IDs")
    print(df["Id"].nunique())
    print("\nDate range:")
    print(df["Date"].min(),"to",df["Date"].max())
    print("\nProducts:")
    print(df["Product_Name"].value_counts())
    print("\nFeature Types:")
    print(df["Feature_Type"].value_counts())

    print("\nCustomer Types:")
    print(df["user_kind"].value_counts())

def format_percentage_change(value):
    if pd.isna(value):
        return "—"

    if value > 0:
        return f"↑ {value:.2f}% increase"

    if value < 0:
        return f"↓ {abs(value):.2f}% decrease"

    return "→ 0.00% no change"

def monthly_thumbs_down_count(df:pd.DataFrame)->pd.DataFrame:
    result=(
        df.groupby(df['Date'].dt.to_period("M"))["Id"]
        .nunique()
        .reset_index(name="thumbs_down_count")
    )
    result["year_month"]=result["Date"].astype(str)
    return result[["year_month","thumbs_down_count"]]

def top_products_current_month(df:pd.DataFrame)->pd.DataFrame:
    current_month=df["Date"].dt.to_period("M").max()
    current_month_df=df[df["Date"].dt.to_period("M")==current_month]
    product_counts=(current_month_df.groupby("Product_Name")["Id"]
                    .nunique()
                    .reset_index(name="count"))
    #total unique feedback id current month
    total_count=current_month_df["Id"].nunique()
    product_counts["Percentage"]=(product_counts["count"]/total_count*100)
    result=(
        product_counts.sort_values("count", ascending=False)
        .head(3)
        .reset_index(drop=True)
    )
    return result

def top_feature_current_month(df:pd.DataFrame)->pd.DataFrame:
    current_month=df["Date"].dt.to_period("M").max()
    current_month_df=df[df["Date"].dt.to_period("M")==current_month]
    product_counts=(current_month_df.groupby(["Product_Name","Feature_Type"])["Id"]
            .nunique()
            .reset_index(name="count"))
    total_count=current_month_df["Id"].nunique()
    product_counts["Percentage"]=product_counts["count"]/total_count*100
    result=(product_counts.sort_values("count",ascending=False).head(3).reset_index(drop=True))
    return result

def top_user_kind(df:pd.DataFrame)->pd.DataFrame:
    current_month=df["Date"].dt.to_period("M").max()
    current_df=df[df["Date"].dt.to_period("M")==current_month]
    total_user_kind=(current_df.groupby("user_kind")["Id"]
                     .nunique()
                     .reset_index(name="count"))
    total_count=current_df["Id"].nunique()
    total_user_kind["Percentage"]=total_user_kind["count"]/total_count*100
    result=(total_user_kind.sort_values("count", ascending=False).head(3)
            .reset_index(drop=True))
    return result

def monthly_comparison(
    df: pd.DataFrame,
    group_column: list[str]
) -> pd.DataFrame:

    # Find current and previous month
    current_month = df["Date"].dt.to_period("M").max()
    previous_month = current_month - 1

    # Filter data
    current_month_df = df[
        df["Date"].dt.to_period("M") == current_month
    ]

    previous_month_df = df[
        df["Date"].dt.to_period("M") == previous_month
    ]

    # Previous month counts
    previous_counts = (
        previous_month_df
        .groupby(group_column)["Id"]
        .nunique()
        .reset_index(name="previous_month_count")
    )

    # Current month counts
    current_counts = (
        current_month_df
        .groupby(group_column)["Id"]
        .nunique()
        .reset_index(name="current_month_count")
    )

    # Monthly totals
    previous_total = previous_month_df["Id"].nunique()
    current_total = current_month_df["Id"].nunique()

    # Monthly percentage contribution
    previous_counts["previous_month_percentage"] = (
        previous_counts["previous_month_count"]
        / previous_total
        * 100
    ).round(2)

    current_counts["current_month_percentage"] = (
        current_counts["current_month_count"]
        / current_total
        * 100
    ).round(2)

    # Merge both months
    result = pd.merge(
        previous_counts,
        current_counts,
        on=group_column,
        how="outer"
    )

    # Missing values mean the group didn't exist in that month
    result[
        ["previous_month_count", "current_month_count"]
    ] = result[
        ["previous_month_count", "current_month_count"]
    ].fillna(0)

    result[
        ["previous_month_percentage", "current_month_percentage"]
    ] = result[
        ["previous_month_percentage", "current_month_percentage"]
    ].fillna(0)

    # Convert counts back to integers
    result[
        ["previous_month_count", "current_month_count"]
    ] = result[
        ["previous_month_count", "current_month_count"]
    ].astype(int)

    # Month-over-month percentage change
    result["percentage_change"] = (
        (
            result["current_month_count"]
            - result["previous_month_count"]
        )
        / result["previous_month_count"]
        * 100
    ).round(2)

    # Percentage change is undefined when previous month = 0
    result.loc[
        result["previous_month_count"] == 0,
        "percentage_change"
    ] = pd.NA

    # Sort by current-month count
    result = (
        result
        .sort_values("current_month_count", ascending=False)
        .reset_index(drop=True)
    )

    return result


if __name__=="__main__":
    df=load_feedback_data(BASE_DIR/"Data/trust_safety_data.csv")
    inspect_data(df)
    monthly_counts=monthly_thumbs_down_count(df)
    print("\n====monthly_count====")
    print(monthly_counts)
    top_products=top_products_current_month(df)
    print("\n===== TOP 3 PRODUCTS - CURRENT MONTH =====")
    print(top_products)
    print("\n=====Top 3 Feature Type Percentage")
    print(top_feature_current_month(df))
    print("\n======Top Customer Type")
    print(top_user_kind(df))
    print("\n========Product Monthly Comparison")
    print(monthly_comparison(df, ["Product_Name"]))
    print("\n========Feature_Type Monthly Comparison")
    print(monthly_comparison(df, ["Product_Name","Feature_Type"]))
    print("\n========Customer Type Monthly Comparison")
    print(monthly_comparison(df, ["user_kind"]))

