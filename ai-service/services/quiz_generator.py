from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)


def generate_quiz(text):

    prompt = f"""
Generate 3 quiz questions based on the following study material.

{text[:1500]}
"""

    result = generator(prompt, max_length=200)

    return result[0]["generated_text"]