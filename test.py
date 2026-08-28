# nums = [1, 2, 2, 3, 1, 4, 2, 3]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# print(di)

# nums = [4, 2, 7, 2, 8, 4]
# def first_encountered(li):
#     di={}
#     for i in li:
#         if i in di:
#             di[i]+=1
#             if di[i]>1:
#                 return i
#         else:
#             di[i]=1
#
# def first_encountered(li):
#     di={}
#     for i in li:
#         if i in di:
#             return i
#         else:
#             di[i]=1
# print(first_encountered(nums))
# def counte(li):
#     di={}
#     for i in set(nums):
#         b=li.count(i)
#         di[i]=b
#     return di
# print(counte(nums))

# nums = [3, 2, 4]
# target=6
# for i in range(len(nums)-1):
#     res=nums[i]+nums[i+1]
#     if res==target:
#         print(nums[i],nums[i+1])

from analytics.qualitative_analysis import analysis_runner
import pandas as pd
from config import BASE_DIR
from analytics.tools import (get_overall_theme_analysis
,get_historical_theme_analysis, get_product_theme_analysis,
    get_product_feature_theme_analysis,
get_historical_product_theme_analysis,get_historical_product_feature_theme_analysis,
    get_product_feature_theme_mom,get_new_issue_analysis,get_disappeared_issue_analysis, get_recurring_issue_analysis,get_feedback_evidence)
# original_df = pd.read_csv(
#     BASE_DIR / "Data" / "trust_safety_data.csv",
#     encoding="cp1252"
# )
#
# classified_df = pd.read_csv(
#     BASE_DIR / "Data" / "classified_feedback.csv"
# )
#
# safety_df = analysis_runner(
#     classified_df,
#     original_df
# )
# print(get_overall_theme_analysis(safety_df).to_string())
# print(get_historical_theme_analysis(safety_df).to_string())
# print(get_product_theme_analysis(safety_df).to_string(index=False))
# print(get_product_feature_theme_analysis(safety_df).to_string(index=False))
# print(get_historical_product_theme_analysis(safety_df).to_string(index=False))
# print(get_historical_product_feature_theme_analysis(safety_df).to_string(index=False))
# print(get_product_feature_theme_mom(safety_df).to_string(index=False))
# print(get_new_issue_analysis(safety_df).to_string(index=False))
# print(get_recurring_issue_analysis(safety_df).to_string(index=False))
# print(get_disappeared_issue_analysis(safety_df).to_string(index=False))
# result = get_feedback_evidence(
#     safety_df,
#     [
#         52544451,
#         51928916,
#         51972983
#     ]
# )
#
# print(result.to_string(index=False))

# nums = [3, 2, 8, 4]
# target=6
# di={}
# for i in nums:
#     res=target-i
#     if res in di:
#         print([res,i])
#         break
#     else:
#         di[i]=1
# print(di)

# names = ["Alice", "Bob", "Charlie", "David"]
# scores = [85, 92, 78, 90]

# for i in zip(names,scores):
#     di[i[0]]=i[1]
# di={}
# for i in range(len(names)):
#     di[names[i]]=scores[i]
# print(di)


employees = {
    "Alice": 85000,
    "Bob": 62000,
    "Charlie": 95000,
    "David": 58000,
    "Eva": 72000
}

di={key:value for key,value in employees.items() if value>70000}
print(di)









