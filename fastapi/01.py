# my own notes, in order to test this, run
# uvicorn <filename>:app --reload
# i.e: uvicorn 01:app --reload

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import asyncio

# Exercise 01
app = FastAPI()

@app.get("/agent")
async def get_docs():
    # python dict
    return {
        "name" : "an agent",
        "status" : "ready"
    }


# Exercise 02
class ChatRequest(BaseModel):
    message: str

@app.post("/agent/chat")
async def agent_chat(req: ChatRequest):
    body = req.message

    await asyncio.sleep(1) # we mimicking a 1s wait
    return {
        "answer": f"Processed: {body}"
    }

# Exercise 03
@app.get("/agent/progress")
async def agent_progress():

    async def event_generator():
        for i in range(3):
            if i == 0: yield ("Starting analysis...\n")
            elif i == 1: yield ("Fetching...\n")
            elif i == 2: yield ("Done!\n")
            await asyncio.sleep(1)
        yield (f"Thats it, what else do you want..\n")
    
    return StreamingResponse(event_generator(), media_type="text/plain")
    