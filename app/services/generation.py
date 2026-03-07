from transformers import pipeline

# Load text generation model (simple local pipeline for now)
generator = pipeline("text-generation", model="gpt2")

def generate_answer(context: str, question: str):
    prompt = f"Context:\n{context}\n\nQuestion:\n{question}\n\nAnswer:"
    response = generator(prompt, max_length=200, num_return_sequences=1)
    return response[0]["generated_text"]
    return response[0]["generated_text"]