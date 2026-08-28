from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

from analytics.tools import get_overall_theme_analysis
from analytics.agent_context import get_safety_data

@tool
def overall_theme_tool():
    """
    Get the overall occurrence count of each safety theme
    in the current uploaded dataset.
    """
    safety_df = get_safety_data()
    result=get_overall_theme_analysis(safety_df)
    return result.to_dict(orient="records")

def create_qa_agent():
    llm=ChatOpenAI(
        temperature=0
    )
    llm_with_tools=llm.bind_tools([overall_theme_tool])
    return llm_with_tools

def ask_agent(question:str):
    agent=create_qa_agent()
    response=agent.invoke(question)
    if response.tool_calls:
        tool_call=response.tool_calls[0]
        tool_result=overall_theme_tool.invoke(tool_call)
        final_response=agent.invoke(
            [{
                "role":"user",
                "content":question
            }, response,tool_result
            ]
        )
        return final_response
    return response