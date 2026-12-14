
import json
import csv
import time
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from pathlib import Path

from google import genai
from dotenv import load_dotenv

from app.generator import generate_answer
from app.retriever import retrieve_documents
from evaluation.metrics import calculate_metrics

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

BASE_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_FILE = BASE_DIR / "evaluation" / "test_questions.json"
RESULTS_DIR = BASE_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

client = genai.Client()


def call_with_retry(function, max_attempts=5):
    """Retry Gemini requests with rate-limit-aware waiting."""

    for attempt in range(max_attempts):
        try:
            return function()

        except Exception as error:
            error_text = str(error)

            is_rate_limit = (
                "429" in error_text
                or "RESOURCE_EXHAUSTED" in error_text
            )

            is_temporary = (
                is_rate_limit
                or "503" in error_text
                or "500" in error_text
                or "UNAVAILABLE" in error_text
                or "INTERNAL" in error_text
            )

            if not is_temporary or attempt == max_attempts - 1:
                raise

            # Extract retry delay if provided by Gemini.
            match = re.search(
                r"retryDelay.*?(\d+)s",
                error_text,
                re.IGNORECASE | re.DOTALL
            )

            if match:
                wait_time = int(match.group(1)) + 3
            elif is_rate_limit:
                wait_time = 60
            else:
                wait_time = 10 * (2 ** attempt)

            wait_time = min(wait_time, 120)

            print(
                f"\nTemporary API error. "
                f"Retrying in {wait_time} seconds "
                f"({attempt + 1}/{max_attempts})..."
            )

            time.sleep(wait_time)


def judge_faithfulness(question, answer, context):
    """Check whether the answer is supported by retrieved context."""

    prompt = f"""
You are evaluating a Retrieval-Augmented Generation system.

Question:
{question}

Retrieved context:
{context}

Generated answer:
{answer}

Determine whether the generated answer is supported by the retrieved context.

Return only:
TRUE
or
FALSE
"""

    response = call_with_retry(
        lambda: client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty evaluation response.")

    result = response.text.strip().upper()

    return result.startswith("TRUE")


def save_results(results):
    """Save evaluation progress after each question."""

    json_path = RESULTS_DIR / "evaluation_results.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    csv_path = RESULTS_DIR / "evaluation_results.csv"

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "id",
            "question",
            "hit",
            "faithful",
            "answer",
            "error"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def main():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    print(f"Starting evaluation of {len(questions)} questions...")

    for index, item in enumerate(questions):

        question_id = item["id"]
        question = item["question"]
        relevant_ids = set(item["relevant_document_ids"])

        print("\n" + "-" * 55)
        print(f"Question {question_id}: {question}")

        result = {
            "id": question_id,
            "question": question,
            "hit": None,
            "faithful": None,
            "answer": "",
            "error": ""
        }

        try:
            # Step 1: Retrieve relevant documents.
            retrieved_docs = retrieve_documents(
                question,
                top_k=5
            )

            retrieved_ids = {
                chunk["document_id"]
                for chunk in retrieved_docs
            }

            hit = bool(relevant_ids.intersection(retrieved_ids))

            result["hit"] = hit

            print(f"Retrieval hit: {hit}")

            # Step 2: Generate the answer.
            answer = call_with_retry(
                lambda: generate_answer(question)
            )

            result["answer"] = answer

            # Step 3: Prepare retrieved context.
            context = "\n\n".join(
                chunk.get("text", "")
                for chunk in retrieved_docs
            )

            # Step 4: Evaluate answer faithfulness.
            faithful = judge_faithfulness(
                question,
                answer,
                context
            )

            result["faithful"] = faithful

            print(f"Faithful: {faithful}")

        except Exception as error:
            result["error"] = str(error)
            print(f"Evaluation failed: {error}")

        results.append(result)

        # Save progress after every question.
        save_results(results)

        # Pause between questions to reduce API rate limits.
        if index < len(questions) - 1:
            print("\nWaiting 5 seconds before next question...")
            time.sleep(5)

    # Calculate final metrics.
    metrics = calculate_metrics(results)

    completed = sum(
        1 for item in results
        if item["hit"] is not None
        and item["faithful"] is not None
    )

    failed = len(results) - completed

    summary = {
        **metrics,
        "total_questions": len(questions),
        "fully_completed": completed,
        "incomplete_questions": failed
    }

    with open(
        RESULTS_DIR / "summary.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(summary, file, indent=4)

    print("\n" + "=" * 55)
    print("EVALUATION SUMMARY")
    print("=" * 55)

    print(
        f"Retrieval Hit Rate: "
        f"{metrics['retrieval_hit_rate'] * 100:.2f}%"
    )

    print(
        f"Answer Faithfulness: "
        f"{metrics['answer_faithfulness'] * 100:.2f}%"
    )

    print(f"Total questions: {len(questions)}")
    print(f"Fully completed: {completed}")
    print(f"Incomplete questions: {failed}")

    print("\nResults saved in the results folder.")


if __name__ == "__main__":
    main()
