from fastapi import FastAPI
from services.pdf_reader import extract_text_from_pdf
from services.summarizer import summarize_text
from services.quiz_generator import generate_quiz
from services.qa_system import ask_question

app = FastAPI()


@app.post("/summarize")
def summarize(file_path: str):

    text = extract_text_from_pdf(file_path)

    summary = summarize_text(text)

    return {"summary": summary}


@app.post("/quiz")
def quiz(file_path: str):

    text = extract_text_from_pdf(file_path)

    quiz = generate_quiz(text)

    return {"quiz": quiz}


@app.post("/ask")
def ask(file_path: str, question: str):

    text = extract_text_from_pdf(file_path)

    answer = ask_question(question, text)

    return {"answer": answer}