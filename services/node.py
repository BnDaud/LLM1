from schema.agentschema import AgentSchema
from models.supervisor import supervisor
from models.writeragent import writer
from models.toolagent import ToolAgent
from models.retrieveragent import  Ragmodel



def SupervisorNode(state:AgentSchema):
    decision = supervisor.invoke(state["messages"])
    next_agent =  decision["next_agent"]
    print(next_agent)

    return  {"next_agent": next_agent}

def retrieverNode(state :AgentSchema):

    query = state["messages"][0].content
    response = Ragmodel(query)
    
    return {"messages":[response]}
    

def toolNode(state : AgentSchema):
    response = ToolAgent.invoke({"messages": state["messages"]})

    return {"messages" : response["messages"][len(state["messages"]) : ]}

def writer_node (state:AgentSchema):
    result = writer.invoke(state["messages"])

    return {"messages" : [result]}

    