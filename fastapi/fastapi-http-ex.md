Let's do a mini FastAPI coding lab. Since you already know Spring Boot and JavaScript, these exercises focus on writing Python yourself, not memorizing syntax.

You'll build three endpoints, progressing from a normal response to async operations and streaming with `yield`.

## Setup

Create `main.py`:

```
from fastapi import FastAPIfrom fastapi.responses import StreamingResponseimport asyncioapp = FastAPI()
```

Run it with:

```
uvicorn main:app --reload
```

Test your endpoints at `http://127.0.0.1:8000/docs`.

## Exercise 1 — Normal response

Beginner

Goal: Write a `GET /agent` endpoint that returns a complete JSON response.

Expected response:

```
{
  "name": "FleetDataAssistant",
  "status": "ready"
}
```

Requirements:

- Use `@app.get(...)`.
- Create an `async def` function.
- Return a Python dictionary.
- Don't use `StreamingResponse` or `yield`.

Starter:

```
@app.get("/agent")async def get_agent():    # TODO: Return the JSON response    ...
```

Hint: Python dictionaries use `{ "key": value }`, and FastAPI automatically converts the returned dictionary to JSON.

## Exercise 2 — Async operation with `await`

Intermediate

Goal: Write a `POST /agent/chat` endpoint that simulates waiting for an AI response.

Request body:

```
{
  "message": "Show me EV dashboards"
}
```

Expected response:

```
{
  "answer": "Processed: Show me EV dashboards"
}
```

Requirements:

- Define a Pydantic model named `ChatRequest` with `message: str`.
- Accept the model as a function parameter.
- Use `await asyncio.sleep(1)` to simulate an asynchronous operation.
- Return the answer as a dictionary.

Starter:

```
from pydantic import BaseModelclass ChatRequest(BaseModel):    # TODO: Define the message field    ...@app.post("/agent/chat")async def chat(request: ChatRequest):    # TODO: Wait asynchronously for 1 second    # TODO: Return the processed message    ...
```

Think about: Why is `request.message` available, even though the client sends JSON?

## Exercise 3 — Stream with `yield`

Challenge

Goal: Write a `GET /agent/progress` endpoint that sends three progress messages one at a time.

Expected messages:

```
Starting analysis...
Fetching dashboard metadata...
Analysis complete!
```

Requirements:

- Define an asynchronous generator using `async def event_generator():`.
- Use `yield` to produce each message.
- Use `await asyncio.sleep(1)` between messages.
- Return a `StreamingResponse` with `media_type="text/plain"`.

Starter:

```
@app.get("/agent/progress")async def progress():    async def event_generator():        # TODO: Yield the first message        ...        # TODO: Wait 1 second asynchronously        # TODO: Yield the second message        ...        # TODO: Wait another second        # TODO: Yield the final message        ...    return StreamingResponse(        # TODO: Pass the generator        ...,        media_type="text/plain"    )
```

Test it with:

```
curl -N http://127.0.0.1:8000/agent/progress
```

You should see the messages arrive progressively. `-N` disables curl's output buffering.

Note that this exercise uses plain text, not SSE, so you don't need to add `data:` prefixes.

## Bonus — Test your understanding

1\. Which pattern needs a Pydantic model to validate the JSON body?

Exercise 1

Exercise 2

Exercise 3

2\. What does await asyncio.sleep(1) do?

Sends a chunk to the client

Waits asynchronously for one second

Ends the HTTP response

3\. What does yield do in Exercise 3?

Produces a piece of output from the generator

Validates the request body

Registers the endpoint

Your turn: Try writing all three endpoints before looking anything up. Send me your code, even if it has errors. I'll review it like a code review: correctness first, then Python syntax, then whether your use of async and streaming makes sense.