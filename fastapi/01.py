# my own notes, in order to test this, run
# uvicorn <filename>:app --reload
# i.e: uvicorn 01:app --reload

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/agent")
async def get_docs():
    # python dict
    return {
        "name" : "an agent",
        "status" : "ready"
    }

# umm idk how to define the type here
# but without basemodel how would it have looked like for us to define a certain type, i.e in request body?
ChatRequest = {
    message : str
}

# ok but then im looking at an example fastapi and they use the import BaseModel
# and it has this specific way of defining a type
# in java, this woulda been a whoe class under the request/.
class ChatRequest(BaseModel):
    message : str

@app.post("/agent/chat")
async def chat(req : ChatRequest):
    body = req.message
    if (body) :

        await asyncio.sleep(1) # we mimicking a 1s wait right?
        return {
            "answer": "Processed: Show me EV dashboards"
        }

