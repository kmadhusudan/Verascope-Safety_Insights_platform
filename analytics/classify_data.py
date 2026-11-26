
import pandas as pd
from analytics.qualitative import classify_feedback


def run_classification(df: pd.DataFrame) -> pd.DataFrame:
    results = []

    for _, row in df.iterrows():

        result = classify_feedback(
            feedback_id=row["Id"],
            product_name=row["Product_Name"],
            feature_type=row["Feature_Type"],
            user_comment=row["User_Comment"]
        )

        results.append({
            "Id": result.Id,
            "llm_is_safety": result.is_safety_issue,
            "llm_theme": result.theme,
            "llm_emerging_theme": result.emerging_theme,
            "llm_confidence": result.confidence,
            "llm_reason": result.reason
        })

    return pd.DataFrame(results)


#
# if __name__ == "__main__":
#
#     df = pd.read_csv(
#         BASE_DIR / "Data" / "trust_safety_data.csv",
#         encoding="cp1252"
#     )
#
#     classification_results = run_classification(df)
#
#     classification_results.to_csv(
#         BASE_DIR / "Data" / "classified_feedback.csv",
#         index=False
#     )
#
#     print("\n===== CLASSIFICATION RESULTS =====")
#     print(
#         classification_results.to_string(index=False)
#     )