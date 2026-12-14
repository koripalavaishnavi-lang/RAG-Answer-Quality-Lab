
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import json
import time

BASE_DIR = Path("data/documents")

SOURCES = {
    "python": [
        ("Python Tutorial", "https://docs.python.org/3/tutorial/index.html"),
        ("Python Introduction", "https://docs.python.org/3/tutorial/introduction.html"),
        ("Python Control Flow", "https://docs.python.org/3/tutorial/controlflow.html"),
        ("Python Data Structures", "https://docs.python.org/3/tutorial/datastructures.html"),
        ("Python Modules", "https://docs.python.org/3/tutorial/modules.html"),
        ("Python Input Output", "https://docs.python.org/3/tutorial/inputoutput.html"),
        ("Python Errors", "https://docs.python.org/3/tutorial/errors.html"),
        ("Python Classes", "https://docs.python.org/3/tutorial/classes.html"),
    ],
    "fastapi": [
        ("FastAPI Introduction", "https://fastapi.tiangolo.com/"),
        ("FastAPI First Steps", "https://fastapi.tiangolo.com/tutorial/first-steps/"),
        ("FastAPI Path Parameters", "https://fastapi.tiangolo.com/tutorial/path-params/"),
        ("FastAPI Query Parameters", "https://fastapi.tiangolo.com/tutorial/query-params/"),
        ("FastAPI Request Body", "https://fastapi.tiangolo.com/tutorial/body/"),
    ],
    "machine_learning": [
        ("ML Supervised Learning", "https://scikit-learn.org/stable/supervised_learning.html"),
        ("ML Unsupervised Learning", "https://scikit-learn.org/stable/unsupervised_learning.html"),
        ("ML Model Selection", "https://scikit-learn.org/stable/model_selection.html"),
        ("ML Preprocessing", "https://scikit-learn.org/stable/modules/preprocessing.html"),
        ("ML Metrics", "https://scikit-learn.org/stable/modules/model_evaluation.html"),
        ("ML Pipelines", "https://scikit-learn.org/stable/modules/compose.html"),
    ],
    "software_engineering": [
        ("Git Introduction", "https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control"),
        ("Git Basics", "https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository"),
        ("Git Branching", "https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell"),
        ("Git Workflow", "https://git-scm.com/book/en/v2/Distributed-Git-Distributed-Workflows"),
        ("Pytest Introduction", "https://docs.pytest.org/en/stable/getting-started.html"),
        ("Pytest Assertions", "https://docs.pytest.org/en/stable/how-to/assert.html"),
    ]
}

metadata = []
success = 0

headers = {
    "User-Agent": "RAG-Answer-Quality-Lab/1.0"
}

for category, documents in SOURCES.items():

    folder = BASE_DIR / category
    folder.mkdir(parents=True, exist_ok=True)

    for title, url in documents:

        print(f"\nDownloading: {title}")

        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=30
            )
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            for element in soup([
                "script", "style", "nav",
                "footer", "header"
            ]):
                element.decompose()

            main = soup.find("main") or soup.body

            if main is None:
                raise ValueError("No readable page content found")

            content = main.get_text(
                separator="\n",
                strip=True
            )

            if len(content) < 500:
                raise ValueError("Extracted content is too short")

            filename = (
                title.lower()
                .replace(" ", "_")
                .replace("-", "_")
                + ".txt"
            )

            file_path = folder / filename

            file_path.write_text(
                f"TITLE: {title}\n"
                f"SOURCE: {url}\n\n"
                f"{content}",
                encoding="utf-8"
            )

            metadata.append({
                "title": title,
                "category": category,
                "source": url,
                "file": str(file_path),
                "characters": len(content)
            })

            success += 1

            print(f"Saved successfully: {filename}")

        except Exception as error:
            print(f"FAILED: {title}")
            print(f"Reason: {error}")

        time.sleep(1)

metadata_path = Path("data/document_metadata.json")

metadata_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

metadata_path.write_text(
    json.dumps(metadata, indent=4),
    encoding="utf-8"
)

print("\n========== COLLECTION SUMMARY ==========")
print(f"Successfully collected: {success}")
print(f"Failed: {25 - success}")
print(f"Metadata saved to: {metadata_path}")
