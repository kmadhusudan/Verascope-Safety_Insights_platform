from analytics.qa_agent import create_qa_agent

agent=create_qa_agent()
response=agent.invoke("what are the most common safety themes?")
print(response.content)

# tool_calls=[{'name': 'overall_theme_tool', 'args': {}, 'id': 'call_ipTp9oU1DhNr4KCvF2VouUPV', 'type': 'tool_call'}]
# print(tool_calls[0])