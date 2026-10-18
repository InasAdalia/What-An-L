# lg-01 — Your first LangGraph: a classifier → responder graph
#
# The graph:
#   START → classify → [technical_answer | general_answer] → END
#
# This mirrors the router pattern in AIRFD:
#   FleetDataAssistant → [DashboardExpert | DataAnalyst | GuardRailAgent] → END
#
# [LG] Official docs — LangGraph intro: https://langchain-ai.github.io/langgraph/tutorials/introduction/
# [LG] Official docs — StateGraph: https://langchain-ai.github.io/langgraph/reference/graphs/

from typing import TypedDict                         # [PY] TypedDict = typed object/dict
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END   # [LG] the graph builder + sentinel nodes


# ── 1. State ─────────────────────────────────────────────────────────────────
# [LG] State is a TypedDict — a plain Python dict with type annotations.
#      Every node receives the full state and returns a dict of only the keys it changed.
#      LangGraph merges those partial updates back into the state automatically.
#
# [PY] TypedDict is like a TypeScript interface:
#      type State = { user_input: string; route: string; answer: string }
class GraphState(TypedDict):
    user_input: str   # set before the graph runs
    route: str        # filled in by classify node
    answer: str       # filled in by the answer node


# ── 2. Model ──────────────────────────────────────────────────────────────────
llm = ChatOllama(model="llama3.2:3b")


# ── 3. Nodes ──────────────────────────────────────────────────────────────────
# [LG] A node is just a Python function: (state: GraphState) -> dict
#      The dict it returns is MERGED into the state — you only return changed keys.

def classify(state: GraphState) -> dict:
    # TODO: call the LLM with this prompt:
    #   "Is this question technical or general? 
    #   Reply with ONLY one word: technical or general.\nQuestion: {state['user_input']}"
    #   Then return {"route": <the llm response, stripped and lowercased>}
    prompts = [
        SystemMessage("""
        You must classify whether the user question is technical or general. 
        Reply ONLY with one word: techincal or general. 
        No periods or characters"""),
        HumanMessage(state["user_input"]) # not state.user_input, similar to hashmaps ig
    ]

    result = llm.invoke(prompts)
    route = result.content.lower().strip().strip(".")
    if (route not in ('technical', 'general') ):
        route = 'general'
        # default to general but is this a good practice? 
        # what if the AI genuinely was going to answer techincal but it says 'deeply technical'
    return { "route" : route }


def technical_answer(state: GraphState) -> dict:
    # TODO: call the LLM with a prompt that tells it to answer technically and in depth.
    # Use state["user_input"] as the question.
    # Return {"answer": <the llm response>}
    prompts = [
        SystemMessage("""
        You must answer user's question in depth and fully technical
        """),
        HumanMessage(state["user_input"])
    ]

    result = llm.invoke(prompts)
    return { "answer" : result.content }


def general_answer(state: GraphState) -> dict:
    # TODO: call the LLM with a prompt that tells it to keep the answer simple and friendly.
    # Use state["user_input"] as the question.
    # Return {"answer": <the llm response>}
    prompts = [
        SystemMessage("""
        You must answer user's question simply, in friendly manner and answer in general, not-technical. 
        """),
        HumanMessage(state["user_input"])
    ]

    result = llm.invoke(prompts)
    return { "answer" : result.content }


# ── 4. Routing function ───────────────────────────────────────────────────────
# [LG] A conditional edge uses a function that READS the state and returns a node name (string).
#      LangGraph uses that string to decide where to go next.
#
# [PY] -> str means this function returns a string
def route_question(state: GraphState) -> str:
    # TODO: read state["route"] and return either "technical_answer" or "general_answer"
    route = state["route"]
    if route == "technical" : 
        return "technical_answer" 
    return "general_answer"


# ── 5. Build the graph ────────────────────────────────────────────────────────
# [LG] StateGraph(GraphState) creates a new graph that will carry GraphState as its state.
builder = StateGraph(GraphState)

# [LG] add_node(name, function) — registers the node
builder.add_node("classify", classify)
builder.add_node("technical_answer", technical_answer)
builder.add_node("general_answer", general_answer)

# [LG] add_edge(from, to) — unconditional connection
builder.add_edge(START, "classify")

# [LG] add_conditional_edges(from, routing_fn, {return_value: destination_node})
#      The routing_fn reads the state and returns one of the keys in the dict below.
builder.add_conditional_edges(
    "classify", # from this node
    route_question,
    {
        "technical_answer": "technical_answer",
        "general_answer":   "general_answer",
    }
)

# [LG] Both answer nodes lead to END — the graph stops here
builder.add_edge("technical_answer", END)
builder.add_edge("general_answer", END)

# [LG] compile() turns the builder into a runnable graph (like building a Spring context)
graph = builder.compile()


# ── 6. Run it ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    question = input("Ask a question: ")

    # [LG] invoke() runs the full graph synchronously and returns the final state
    final_state = graph.invoke({"user_input": question, "route": "", "answer": ""})

    print(f"\n[Route decided]: {final_state['route']}")
    print(f"\n[Answer]:\n{final_state['answer']}")
