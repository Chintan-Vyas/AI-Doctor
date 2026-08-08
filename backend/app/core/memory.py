from collections import deque

# Max messages remembered per session
MAX_MEMORY = 6

# In-memory store (session_id -> messages)
conversation_store = {}


def get_memory(session_id: str):
    if session_id not in conversation_store:
        conversation_store[session_id] = deque(maxlen=MAX_MEMORY)
    return conversation_store[session_id]


def add_message(session_id: str, role: str, content: str):
    memory = get_memory(session_id)
    memory.append({
        "role": role,
        "content": content
    })


def build_prompt_with_memory(session_id: str, system_prompt: str):
    memory = get_memory(session_id)
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(list(memory))
    return messages
