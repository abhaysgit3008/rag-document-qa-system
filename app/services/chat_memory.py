chat_history = []

def add_to_history(question, answer):
    chat_history.append({
        "question": question,
        "answer": answer
    })

def get_history():
    return chat_history[-5:]