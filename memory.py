conversation_history = []

def update_memory(role, content, max_len=6):
    conversation_history.append({"role": role, "content": content})
    if len(conversation_history) > max_len:
        conversation_history.pop(0)
    return conversation_history
