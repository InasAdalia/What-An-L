# my own notes, in order to test this, run
# uvicorn <filename>:app --reload
# i.e: uvicorn 01:app --reload

from fastapi import FastAPI

app = FastAPI()

@app.get("/agent")
async def get_docs():
    # python dict
    return {
        "name" : "an agent",
        "status" : "ready"
    }

