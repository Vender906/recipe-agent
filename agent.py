from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage

from tools.recipe_tools import ALL_TOOLS
from utils.prompts import SYSTEM_PROMPT

# ── Model init ────────────────────────────────────────────
llm              = ChatOllama(model="qwen3:8b", temperature=0.7)
llm_with_tools   = llm.bind_tools(ALL_TOOLS)
llm_stream       = ChatOllama(model="qwen3:8b", temperature=0.7)  # for streaming

TOOLS_MAP = {t.name: t for t in ALL_TOOLS}


# ══════════════════════════════════════════════════════════
# History converter
# ══════════════════════════════════════════════════════════
def convert_history(gradio_history: list) -> list:
    """Convert Streamlit/Gradio history → LangChain messages."""
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for msg in gradio_history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            messages.append(AIMessage(content=msg["content"]))
    return messages


# ══════════════════════════════════════════════════════════
# Run agent — returns full response (no streaming)
# ══════════════════════════════════════════════════════════
def run_agent(message: str, history: list) -> str:
    """
    Run the agent with tool-calling support.
    Returns the final text response.
    """
    messages = convert_history(history)
    messages.append(HumanMessage(content=message))

    print(f"\n{'='*50}")
    print(f"👤 User: {message}")

    for step in range(5):
        response = llm_with_tools.invoke(messages)

        # ── No tool call → final answer ───────────────────
        if not response.tool_calls:
            print(f"✅ Final answer at step {step + 1}")
            print(f"{'='*50}\n")
            return response.content

        # ── Tool call ─────────────────────────────────────
        print(f"\n🔧 Step {step + 1} — calling tools:")
        messages.append(response)

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id   = tool_call["id"]

            print(f"  🛠️  Tool: '{tool_name}' | Args: {tool_args}")

            if tool_name in TOOLS_MAP:
                tool_result = TOOLS_MAP[tool_name].invoke(tool_args)
                print(f"  ✅ Done")
            else:
                tool_result = f"Tool '{tool_name}' not found."
                print(f"  ❌ Tool not found!")

            messages.append(ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_id,
            ))

    return "Sorry, I couldn't generate a response. Please try again."


# ══════════════════════════════════════════════════════════
# Run agent with STREAMING — yields chunks
# ══════════════════════════════════════════════════════════
def run_agent_stream(message: str, history: list):
    """
    Run the agent and stream the final response chunk by chunk.
    
    Flow:
      1. First call WITH tools → check if agent wants to use a tool
      2. If yes → execute tool, inject result, stream final answer
      3. If no  → stream direct answer
    
    Yields: str chunks
    """
    messages = convert_history(history)
    messages.append(HumanMessage(content=message))

    print(f"\n{'='*50}")
    print(f"👤 User: {message}")

    # ── Step 1: check for tool calls (non-streaming) ──────
    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        # ── Execute tools ──────────────────────────────────
        print(f"\n🔧 Tool calls detected:")
        messages.append(response)

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id   = tool_call["id"]

            print(f"  🛠️  Tool: '{tool_name}' | Args: {tool_args}")

            if tool_name in TOOLS_MAP:
                tool_result = TOOLS_MAP[tool_name].invoke(tool_args)
                print(f"  ✅ Done")
            else:
                tool_result = f"Tool '{tool_name}' not found."

            messages.append(ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_id,
            ))

        # ── Stream final answer after tool results ─────────
        print(f"🌊 Streaming final answer...")
        for chunk in llm_stream.stream(messages):
            if chunk.content:
                yield chunk.content

    else:
        # ── No tools needed — stream directly ─────────────
        print(f"🌊 Streaming direct answer...")
        messages_direct = convert_history(history)
        messages_direct.append(HumanMessage(content=message))

        for chunk in llm_stream.stream(messages_direct):
            if chunk.content:
                yield chunk.content

    print(f"\n✅ Stream complete")
    print(f"{'='*50}\n")
