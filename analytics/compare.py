import pandas as pd
import numpy as np
from config import BASE_DIR
# # def compare_results(
# #     evaluation_df: pd.DataFrame,
# #     llm_results: pd.DataFrame
# # ) -> pd.DataFrame:
# #
# #     comparison_df = evaluation_df.merge(
# #         llm_results,
# #         on="Id",
# #         how="inner"
# #     )
# #
# #     return comparison_df
# #
# #
# # if __name__ == "__main__":
# #
# #     evaluation_df = pd.read_csv(
# #         BASE_DIR/"Data/evaluation_test.csv"
# #     )
# #
# #     llm_results = pd.read_csv(
# #         BASE_DIR/"Data/llm_evaluation_results.csv"
# #     )
# #
# #     comparison_df = compare_results(
# #         evaluation_df,
# #         llm_results
# #     )
# #
# #     print("\n===== COMPARISON =====")
# #
# #     print(
# #         comparison_df[
# #             [
# #                 "Id",
# #                 "human_is_safety",
# #                 "llm_is_safety",
# #                 "human_theme",
# #                 "llm_theme",
# #                 "llm_confidence"
# #             ]
# #         ].to_string(index=False)
# #     )
# #     #comparison_df.to_csv(BASE_DIR/"Data/comparison_result.csv")
# #
# #
#
# from sklearn.metrics import (
#     accuracy_score,
#     precision_score,
#     recall_score,
#     f1_score,
#     classification_report,
# )
#
# comparison_df=pd.read_csv(BASE_DIR/"Data/comparison_result.csv")
# y_true = comparison_df["human_is_safety"]
# y_pred = comparison_df["llm_is_safety"]
#
# print("\n===== SAFETY DETECTION =====")
#
# print(
#     "Accuracy:",
#     accuracy_score(y_true, y_pred)
# )
#
# print(
#     "Precision:",
#     precision_score(
#         y_true,
#         y_pred,
#         zero_division=0
#     )
# )
#
# print(
#     "Recall:",
#     recall_score(
#         y_true,
#         y_pred,
#         zero_division=0
#     )
# )
#
# print(
#     "F1:",
#     f1_score(
#         y_true,
#         y_pred,
#         zero_division=0
#     )
# )
#
# safety_df = comparison_df[
#     comparison_df["human_is_safety"] == True
# ].copy()
#
# print("\n===== THEME CLASSIFICATION =====")
#
# print(
#     classification_report(
#         safety_df["human_theme"],
#         safety_df["llm_theme"],
#         zero_division=0
#     )
# )
#
# # theme_errors=comparison_df[(comparison_df["human_is_safety"]==True) & (comparison_df["human_theme"]!=comparison_df["llm_theme"])]
# # print(theme_errors[["Id","Product_Name","Feature_Type","User_Comment","human_theme","llm_theme","llm_confidence","llm_reason"]].to_string(index=False))

df = pd.read_csv(
        BASE_DIR/"Data/classified_feedback.csv", encoding='cp1252'
    )

original_df=pd.read_csv(
        BASE_DIR/"Data/trust_safety_data.csv",encoding='cp1252'
    )
df1=df.copy()
df1=df1[df1["llm_is_safety"]==True]
df2=original_df.copy()
safety_df=pd.merge(df1,df2,on="Id",how="inner")[["Id","Date", "Product_Name","Feature_Type","User_Comment",
          "llm_is_safety","llm_theme", "llm_emerging_theme","llm_confidence","llm_reason"]]
safety_df["Year_Month"]=pd.to_datetime(safety_df["Date"]).dt.to_period("M").astype(str)
#print(safety_df.groupby(["llm_theme","Year_Month"])["Id"].nunique())

monthly_product_theme_count=safety_df.groupby(
    ["Year_Month","Product_Name","llm_theme"]
)["Id"].nunique().reset_index(name="occurrence_count").sort_values(["Year_Month","Product_Name"],ascending=[True,False])
print(monthly_product_theme_count.to_string(index=False))
mom=(
    monthly_product_theme_count.pivot_table(
        index=["Product_Name","llm_theme"],
        columns="Year_Month",
        values="occurrence_count",
        fill_value=0
    )
    .reset_index()
)
mom["2026-06"]=mom["2026-06"].astype(int)
mom["2026-07"]=mom["2026-07"].astype(int)
mom["count_change"]=(mom["2026-07"]-mom["2026-06"])
mom["percentage_change"]=np.where(
    mom["2026-06"]==0,
    np.nan,
    (
(mom["2026-07"] - mom["2026-06"])
        / mom["2026-06"]
        * 100
    )
)

def get_mom_status(row):
    previous=row["2026-06"]
    current=row["2026-07"]
    if previous == 0 and current > 0:
        return "↑ New"

    if previous > 0 and current == 0:
        return "↓ Disappeared"

    if current > previous:
        return "↑ Increased"

    if current < previous:
        return "↓ Decreased"

    return "→ No change"

mom["status"]=mom.apply(get_mom_status, axis=1)
mom["percentage_display"]=mom["percentage_change"].apply(
    lambda x: f"{x:.2f}%" if pd.notna(x) else "_"
)

print(mom.to_string(index=False))


# count_by_theme=safety_df.groupby(safety_df["llm_theme"])["Id"].nunique().sort_values(ascending=False)
# print(count_by_theme)
# print(safety_df["llm_emerging_theme"].dropna().value_counts())
# product_theme_count=safety_df.groupby(["Product_Name","llm_theme"])["Id"].nunique().sort_values(ascending=False)
# print(product_theme_count)
# feature_type_theme_count=safety_df.groupby(["Product_Name","Feature_Type","llm_theme"])["Id"].nunique().sort_values(ascending=False)
# print(feature_type_theme_count)
#
# other_df = safety_df[
#     safety_df["llm_theme"] == "OTHER"
# ]
#
# print(
#     other_df[
#         [
#             "Id",
#             "Product_Name",
#             "Feature_Type",
#             "User_Comment",
#             "llm_theme",
#             "llm_emerging_theme",
#             "llm_reason"
#         ]
#     ].to_string(index=False))