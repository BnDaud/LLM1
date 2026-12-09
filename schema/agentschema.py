from typing import TypedDict ,List,Annotated
#from langchain_core.messages import BaseMessage 
from langgraph.graph.message import add_messages , BaseMessage

class AgentSchema(TypedDict):
    messages : Annotated[list[BaseMessage] , add_messages]
    next_agent : str 