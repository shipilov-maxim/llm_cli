import argparse
from retriever import search
from openai import OpenAI
from dotenv import load_dotenv
import os
from rich.console import Console

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
console = Console()


def answer_question(question):
    sources = search(question, top_k=3)
    context = "\n\n".join([f"[{s['id']}] {s['text']}" for s in sources])
    citations = {s["id"]: s["url"] for s in sources}

    prompt = f"""Ответь на вопрос, используя только материалы ниже. 
Добавляй ссылки на источники в виде [id] сразу в тексте, если информация взята оттуда.

Материалы:
{context}

Вопрос:
{question}
"""
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    answer_text = resp.choices[0].message.content
    console.print(answer_text)
    console.print("\nИсточники:")
    for sid, url in citations.items():
        console.print(f"[{sid}]: {url}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="EORA CLI Chat")
    parser.add_argument("question", type=str, help="Вопрос к системе")
    args = parser.parse_args()
    answer_question(args.question)
