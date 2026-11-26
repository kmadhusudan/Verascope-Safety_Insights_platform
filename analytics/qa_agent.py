from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage, SystemMessage, AIMessage
from analytics.prompt import QA_AGENT_PROMPT

from analytics.tools import (
    get_overall_theme_analysis, get_recurring_issue_analysis,
    get_product_theme_analysis,get_product_feature_theme_analysis,
    get_theme_mom,
    get_product_theme_mom,
    get_product_feature_theme_mom,
    get_new_issue_analysis,
    get_disappeared_issue_analysis
)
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

@tool
def recurring_theme_tool():
    """
    Get safety themes that occur repeatedly across multiple months in the
    current uploaded dataset.
    """
    safety_df=get_safety_data()
    result=get_recurring_issue_analysis(safety_df)
    return result.to_dict(orient="records")

@tool
def product_theme_tool():
    """
    Get safety themes grouped by product
    from the current uploaded dataset
    """
    safety_df=get_safety_data()
    result=get_product_theme_analysis(safety_df)
    return result.to_dict(orient="records")

@tool
def product_feature_theme_tool():
    """
    Get safety issues grouped by product, feature, and safety theme
    from the current uploaded dataset.
    """

    safety_df = get_safety_data()

    result = get_product_feature_theme_analysis(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

@tool
def theme_mom_tool():
    """
    Get month-over-month changes in safety theme occurrences
    for the current uploaded dataset.
    """

    safety_df = get_safety_data()

    result = get_theme_mom(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

@tool
def product_theme_mom_tool():
    """
    Get month-over-month changes in safety issues grouped by
    product and safety theme.
    """

    safety_df = get_safety_data()

    result = get_product_theme_mom(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

@tool
def product_feature_theme_mom_tool():
    """
    Get month-over-month changes in safety issues grouped by
    product, feature, and safety theme.
    """

    safety_df = get_safety_data()

    result = get_product_feature_theme_mom(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

@tool
def new_issue_tool():
    """
    Get new safety issues that appeared in the current month
    compared with the previous month.
    """

    safety_df = get_safety_data()

    result = get_new_issue_analysis(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

@tool
def disappeared_issue_tool():
    """
    Get safety issues that disappeared in the current month
    compared with the previous month.
    """

    safety_df = get_safety_data()

    result = get_disappeared_issue_analysis(
        safety_df
    )

    return result.to_dict(
        orient="records"
    )

tools=[overall_theme_tool,recurring_theme_tool,product_theme_tool, product_feature_theme_tool,
    theme_mom_tool,
    product_theme_mom_tool,
    product_feature_theme_mom_tool,
    new_issue_tool,
    disappeared_issue_tool]
tool_map={tool.name:tool for tool in tools}
def create_qa_agent():
    llm=ChatOpenAI(
        temperature=0,
        model="gpt-4.1-mini"
    )
    llm_with_tools=llm.bind_tools(tools)
    return llm_with_tools

MAX_ITERATIONS = 3


def ask_agent(question: str):
    agent = create_qa_agent()

    messages = [
        SystemMessage(content=QA_AGENT_PROMPT),
        {
            "role": "user",
            "content": question
        }
    ]

    for iteration in range(MAX_ITERATIONS):

        print(f"\n--- ITERATION {iteration + 1} ---")

        # LLM decides whether it needs a tool
        response = agent.invoke(messages)

        print("TOOL CALLS:", response.tool_calls)

        # No tool needed → final answer
        if not response.tool_calls:
            print("FINAL ANSWER")
            return response

        # Execute all requested tools
        tool_messages = []

        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]

            print("EXECUTING:", tool_name)

            selected_tool = tool_map[tool_name]

            tool_result = selected_tool.invoke(tool_call)

            tool_message = ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"]
            )

            tool_messages.append(tool_message)

        # Add assistant tool request + tool results
        messages.extend([
            response,
            *tool_messages
        ])

    # Safety fallback if agent keeps requesting tools
    return AIMessage(
        content="I could not complete the analysis within the allowed number of steps."
    )