from fastapi import FastAPI
from graph import run_graph
from schema.make_reqSchema import MakeRequestSchema

app = FastAPI()


@app.post('/query')
def make_request( make_req : MakeRequestSchema):
    response = run_graph(make_req)
    print(response)
    return {"response":response}


