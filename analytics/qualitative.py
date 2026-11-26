from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from analytics.prompt import SAFETY_THEMES, SAFETY_CLASSIFICATION_PROMPT
from analytics.schemas import SafetyClassification
load_dotenv()
def create_safety_classifier():
    llm=ChatOpenAI(
        temperature=0,
        model="gpt-4.1-mini"
    )
    structured_llm=llm.with_structured_output(
        SafetyClassification,
        method="function_calling"
    )
    prompt=ChatPromptTemplate.from_template(
        SAFETY_CLASSIFICATION_PROMPT
    )
    return prompt | structured_llm

def classify_feedback(
        feedback_id,product_name,feature_type, user_comment
):
    classifier=create_safety_classifier()
    themes="\n".join(f"-{theme}" for theme in SAFETY_THEMES)
    result=classifier.invoke(
        {
            "themes":themes,
            "feedback_id":feedback_id,
            "product_name":product_name,
            "feature_type":feature_type,
            "user_comment":user_comment
        }
    )
    return result
# if __name__=="__main__":
#     df=load_feedback_data(BASE_DIR/"Data/trust_safety_data.csv")
#     row=df.iloc[0]
#     result=classify_feedback(
#         feedback_id=row["Id"],
#         product_name=row["Product_Name"],
#         feature_type=row["Feature_Type"],
#         user_comment=row["User_Comment"])
#     print("\n===== CLASSIFICATION RESULT =====")
#     print(result)

