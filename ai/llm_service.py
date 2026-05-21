from transformers import pipeline
import torch

# Small fast model (works on laptop)
MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

generator = pipeline(
    "text-generation",
    model=MODEL_NAME,
    device_map="auto",
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
)

def generate(prompt):

    result = generator(
        prompt,
        max_new_tokens=300,
        temperature=0.7,
        do_sample=True
    )

    text = result[0]["generated_text"]

    return text