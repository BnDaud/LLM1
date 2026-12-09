from pydantic import BaseModel


class MakeRequestSchema(BaseModel):
    req :str