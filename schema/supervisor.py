from typing import TypedDict ,Literal



class SupervisorSchema(TypedDict):
    next_agent : Literal["tool_agent" , "writer" , "retriever" , "END"]