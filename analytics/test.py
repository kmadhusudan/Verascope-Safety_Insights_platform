import pandas as pd
from quantitative import load_feedback_data, BASE_DIR

df= load_feedback_data(BASE_DIR/"Data/trust_safety_data.csv")

# #df1=df[["Id", "Product_Name", "Feature_Type", "User_Comment"]].head(5)
# sample_df=df.sample(n=10,random_state=42)
# sample_df=sample_df[["Id","Product_Name", "Feature_Type", "User_Comment"]]
from pathlib import Path

output_dir = Path("C:/Users/Kumar Madhusudan/Desktop/data")
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(
    output_dir / "evaluation_set.csv",
    index=False
)