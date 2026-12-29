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
@app.post("/agent/progress")
async def agent_progress():

    async def event_generator():
        for i in range(3):
            await asyncio.sleep(1)
            if i == 1: yield ("Starting analysis...")
            elif i == 2: yield ("Fetching...")
            elif i == 3: yield ("Done!")
        await asyncio.sleep(1)
        yield ("Thats it, what else do you want..")
    
    return StreamingResponse(event_generator(), media_type="text/plain")
    