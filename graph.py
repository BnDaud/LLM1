from services.node import SupervisorNode , toolNode , writer_node , retrieverNode
from schema.make_reqSchema import MakeRequestSchema
from schema.agentschema import AgentSchema
from langgraph.graph import StateGraph , END 


graph = StateGraph(AgentSchema)

graph.add_node("supervisor" , SupervisorNode)
graph.add_node("tool_agent" , toolNode)
graph.add_node("writer" , writer_node)
graph.add_node("retriever" , retrieverNode)

graph.set_entry_point("supervisor")
graph.add_conditional_edges(
    "supervisor" , 
    lambda state : state["next_agent"],

    {"retriever":"retriever" , "tool_agent" : "tool_agent" , "writer":"writer" , "END" : END }
)

graph.add_edge("retriever" , "supervisor")
graph.add_edge("tool_agent" , "supervisor")
graph.add_edge("writer" , "supervisor")


graph_app = graph.compile()

def run_graph(query : MakeRequestSchema):
    res = graph_app.invoke({"messages": query.req})

    return res["messages"][-1].content


if __name__ == "__main__":
    res = graph_app.invoke({"messages":"i want you to read the spec.md file and follow it instructions"})

    print(res["messages"][-1].content)