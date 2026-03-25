from transformers import pipeline

qa = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)


def ask_question(question, context):

    result = qa(
        question=question,
        context=context[:2000]
    )

    return result["answer"]