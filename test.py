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


# employees = {
#     "Alice": 85000,
#     "Bob": 62000,
#     "Charlie": 95000,
#     "David": 58000,
#     "Eva": 72000
# }
#
# di={key:value for key,value in employees.items() if value>70000}
# print(di)

# nums = [4, 7, 2, 7, 9, 4, 5]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# max_val=max(di.values())
# for key,value in di.items():
#     if value==max_val:
#         print(key)
#         break

#nums = [1, 2, 3, 2, 4, 1, 5, 2]
#list(set(nums))
# li=[]
# for i in nums:
#     if i not in li:
#         li.append(i)
# print(li)
# di={}
# li=[]
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
#         li.append(i)

# seen=set()
# li=[]
# for i in nums:
#     if i not in seen:
#         li.append(i)
#         seen.add(i)
# print(li)


# nums = [4, 7, 2, 7, 9, 4, 2, 7, 5]
# di={}
# li=[]
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for key,value in di.items():
#     if value>1:
#         li.append(key)
# print(li)

#Find the second largest unique number.
# nums = [10,5,8,3,7,5,3,10]
# largest=0
# second_largest=0
# for i in nums:
#     if i>largest:
#         second_largest=largest
#         largest=i
#     elif i>second_largest and i!=largest:
#         second_largest=i
# print(second_largest)

#Return the word that appears most frequently.
# words = ["apple", "banana", "apple", "orange", "banana", "apple","banana"]
# di={}
# for i in words:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# max_val=max(di.values())
# for key,value in di.items():
#     if value==max_val:
#         print(key)
#         break

nums = [1, 2, 3, 1, 4, 2, 5, 3, 1]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for key, value in di.items():
#     if value==2:
#         print(key)
#         break

#common b/w two lists
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# bc=set(list2)
# li=[]
# for i in list1:
#     if i in bc:
#         li.append(i)
# print(li)


#First non-repeating element
#nums = [4, 5, 1, 2, 1, 4, 5, 2, 9, 11, 17, 11]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for key, value in di.items():
#     if value==1:
#         print(key)
#         break

# names = ["Alice", "Bob", "Charlie", "David"]
# scores = [85, 92, 78, 92]
# max_val=scores[0]
# for score in scores:
#     if score>max_val:
#         max_val=score
# di={}
# li=[]
# for i in range(len(names)):
#     di[names[i]]=scores[i]
# for key, value in di.items():
#     if value==max_val:
#         li.append(key)
# print(li)

# names = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"]
# departments = ["IT", "HR", "IT", "Finance", "HR", "IT"]

# di={}
#
# for i in range(len(names)):
#     department=departments[i]
#     name=names[i]
#     if department in di:
#         di[department].append(name)
#     else:
#         di[department]=[name]

# names = ["Alice", "Bob", "Charlie", "David", "Eva"]
# scores = [85, 92, 78, 92, 88]
# di={}
# for i in range(len(scores)):
#     if scores[i] in di:
#         di[scores[i]].append(names[i])
#     else:
#         di[scores[i]]=[names[i]]
# list1 = [1, 2, 3, 4, 5, 6]
# list2 = [4, 5, 6, 7, 8]
# di={}
# li=[]
# for i in list1:
#     di[i]=1
#
# for i in list2:
#     if i in di:
#         li.append(i)
#         del di[i]
# print(li)

# nums = [4, 7, 1, 9, 3, 6]
# target = 10
# di={}
# for i in nums:
#     if i in di:
#         print(di[i],i)
#     else:
#         com=target-i
#         di[com]=i
# print(di)
#
# nums = [1, 2, 3, 2, 4, 1, 5, 2, 3, 6]
# di={}
# li=[]
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for key, value in di.items():
#     if value>1:
#         li.append(key)
# print(li)

nums = [5, 3, 8, 2, 3, 9, 8, 5]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#         print(i)
#         break
#     else:
#         di[i]=1

# text = "aabbcdde"
# di={}
# for i in text:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for i in text:
#     if di[i]==1:
#         print(i)
#         break
#
# words = ["apple", "banana", "avocado", "blueberry", "apricot", "cherry"]
# di={}
# for i in words:
#     if i[0] in di:
#         di[i[0]].append(i)
#     else:
#         di[i[0]]=[i]
# print(di)

# words = ["cat", "dog", "apple", "hi", "book", "a", "sun"]
# di={}
# for i in words:
#     len_word=len(i)
#     if len_word in di:
#         di[len_word].append(i)
#     else:
#         di[len_word]=[i]
# print(di)

# words = ["apple", "bat", "cat", "elephant", "dog", "umbrella", "ant"]
# di={}
# di["short"]=[]
# di["long"]=[]
# for i in words:
#     len_word=len(i)
#     if len_word<=4:
#         di["short"].append(i)
#     else:
#         di["long"].append(i)
# print(di)
#
# nums = [4, -2, 7, -5, 0, 3, -1, 8]
# di={}
# di["positive"]=[]
# di["negative"]=[]
# di["zero"]=[]
# for i in nums:
#     if i>=1:
#         di["positive"].append(i)
#     elif i<0:
#         di["negative"].append(i)
#     elif i==0:
#         di["zero"].append(i)

# nums = [1, 4, 7, 2, 9, 6, 8, 3]
# di={}
# di["even"]=[]
# di["odd"]=[]
# for i in nums:
#     if i%2==0:
#         di["even"].append(i)
#     else:
#         di["odd"].append(i)

# nums = [4, 2, 4, 3, 2, 4, 5, 2, 2]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# max_val=0
# for key,value in di.items():
#     if value>max_val:
#         max_val=value
# for key,value in di.items():
#     if value==max_val:
#         print(key)

# nums = [5, 7, 3, 9, 7, 2, 3, 8]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for i in nums:
#     if di[i]>1:
#         print(i)
# #         break
# nums = [4, 2, 7, 4, 3, 2, 8, 7, 7, 5]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for key, value in di.items():
#     if value==2:
#         print(key)

# nums = [1, 2, 3, 5, 6, 7]
# var1=sum(nums)
# var2=0
# for i in range(1,nums[-1]+1):
#     var2+=i
# print(var2-var1)

# nums = [4, 2, 4, 3, 2, 4, 5, 2, 2, 3, 3]
# di={}
# for i in nums:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# print(di)
# li=[value for value in di.values()]
# highest=0
# second_highest=0
# for i in li:
#     if i>highest:
#         second_highest=highest
#         highest=i
# for key,value in di.items():
#     if value==second_highest:
#         print(key)

# nums = [12, 5, 8, 20, 15, 20, 12]
# highest = float('-inf')
# second_highest = float('-inf')
# for i in nums:
#     if i>highest:
#         second_highest=highest
#         highest=i
#     elif i>second_highest and i<highest:
#         second_highest=i
# print(highest,second_highest)

# words = ["cat", "elephant", "dog", "butterfly", "fish"]
# di={}
# largest=0
# for i in words:
#     bc=len(i)
#     di[i]=bc
#     if bc>largest:
#         largest=bc
# for key, value in di.items():
#     if value==largest:
#         print(key)

# words = ["cat", "elephant", "dog", "butterfly", "fish", "elephant"]
# di={}
# for i in words:
#     bc=len(i)
#     di[i]=bc
# largest=0
# second_largest=0
# for value in di.values():
#     if value>largest:
#         second_largest=largest
#         largest=value
#     elif value<largest and value>second_largest:
#         second_largest=value
# for key, value in di.items():
#     if value==second_largest:
#         print(key)

# words = ["cat", "elephant", "dog", "butterfly", "fish"]
# cd=len(words)
# total_len=0
# di={}
# for i in words:
#     bc=len(i)
#     total_len+=bc
#     di[i]=bc
# avg=total_len/cd
# for key, value in di.items():
#     if value>avg:
#         print(key)
#         break

# words = ["cat", "elephant", "dog", "butterfly", "fish"]
# total_len=0
# for i in words:
#     bc=len(i)
#     total_len+=bc
# avg=total_len/len(words)
# for i in words:
#     if len(i)>avg:
#         print(i)

# words = ["cat", "elephant", "dog", "butterfly", "fish", "ant", "tiger"]
# di={}
# di["short"]=[]
# di["long"] = []
# for i in words:
#     if len(i)<=4:
#         di["short"].append(i)
#     else:
#         di["long"].append(i)
#
# result={}
# for key,value in di.items():
#     longest = ""
#     for i in value:
#         if len(i)>len(longest):
#             longest=i
#     result[key]=longest

# words = ["cat", "dog", "cat", "elephant", "dog",
#          "cat", "butterfly", "elephant", "dog", "fish"]

# di={}
# for i in words:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# result={}
# largest=0
# for value in di.values():
#     if value>largest:
#         largest=value
# for key,value in di.items():
#     if value==largest:
#         result[key]=value
#
# words = ["cat", "dog", "cat", "bird", "dog",
#          "cat", "fish", "bird", "fish", "fish"]
# di={}
# for i in words:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# largest=0
# second_largest=0
# for value in di.values():
#     if value>largest:
#         second_largest=largest
#         largest=value
#     elif value<largest and value>second_largest:
#         second_largest=value
# for key,value in di.items():
#     if value==second_largest:
#         print(key)

# pairs = [(1, 2), (3, 4), (1, 2), (5, 6), (3, 4)]
# di={}
# for i in pairs:
#     if i in di:
#         di[i]+=1
#     else:
#         di[i]=1
# for i in pairs:
#     if di[i]==2:
#         print(i)
#         break

# list1 = ["apple", "banana", "mango", "apple", "orange"]
# list2 = ["mango", "apple", "grape", "apple", "kiwi"]
# li=[]


df = pd.read_csv(
    BASE_DIR / "Data" / "trust_safety_data.csv",
    encoding="cp1252"
)


import pandas as pd

from analytics.data_quality import validate_dataset

report = validate_dataset(df)

print("\nDATA QUALITY REPORT")
print("-------------------")

for key, value in report.items():
    print(f"\n{key}: {value}")














































