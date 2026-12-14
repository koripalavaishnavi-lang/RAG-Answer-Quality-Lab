# RAG Answer Quality Lab

A Retrieval-Augmented Generation (RAG) system that retrieves relevant information from a custom knowledge base, generates context-grounded answers using Google Gemini, and evaluates answer quality through retrieval relevance and faithfulness metrics.

## Project Overview

Large Language Models can sometimes generate answers that are unsupported by the available information. This project explores how Retrieval-Augmented Generation can improve answer grounding by retrieving relevant documents before generating a response.

The system uses a collection of 25 knowledge-base documents covering Python, FastAPI, Machine Learning, and Software Engineering.

It evaluates the RAG pipeline using 30 test questions and measures retrieval performance and answer faithfulness.

## Key Features

- Document collection and preprocessing.
- Text chunking for efficient retrieval.
- Semantic embeddings using Sentence Transformers.
- FAISS-based vector similarity search.
- Context-based answer generation using Google Gemini.
- Retrieval hit-rate evaluation.
- LLM-based answer faithfulness evaluation.
- JSON and CSV evaluation reports.
- Interactive question-answering interface.

## System Architecture

1. **Document Collection:** Collects technical documents for the knowledge base.
2. **Document Processing:** Loads documents and divides them into smaller chunks.
3. **Embedding Generation:** Converts text chunks into numerical vector representations.
4. **Vector Indexing:** Stores embeddings in a FAISS vector index.
5. **Document Retrieval:** Retrieves the top 5 relevant chunks for a user query.
6. **Answer Generation:** Uses Google Gemini to generate answers based on retrieved context.
7. **Evaluation:** Measures retrieval relevance and answer faithfulness using a test dataset.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Sentence Transformers | Text embeddings |
| FAISS CPU | Vector similarity search |
| Google Gemini API | Answer generation and evaluation |
| NumPy | Numerical processing |
| Pandas | Evaluation data handling |
| Scikit-learn | Machine learning utilities |
| PyMuPDF | PDF document processing |
| BeautifulSoup4 | Web document parsing |
| Requests | Document collection |
| Streamlit | Interactive interface |
| FastAPI | API development |
| Uvicorn | ASGI server |

## Project Structure

```text
RAG-Answer-Quality-Lab/
│
├── app/
│   ├── __init__.py
│   ├── chunking.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── generator.py
│   └── retriever.py
│
├── data/
│   ├── documents/
│   ├── chunks.json
│   └── document_metadata.json
│
├── evaluation/
│   ├── __init__.py
│   ├── evaluate.py
│   ├── metrics.py
│   ├── retrieval_evaluate.py
│   └── test_questions.json
│
├── results/
│   ├── evaluation_results.csv
│   ├── evaluation_results.json
│   ├── retrieval_evaluation.json
│   └── summary.json
│
├── ask.py
├── build_vector_store.py
├── collect_documents.py
├── prepare_dataset.py
├── test_retrieval.py
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd RAG-Answer-Quality-Lab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit API keys or the `.env` file to GitHub.

## Running the Project

### Step 1: Collect documents

```bash
python collect_documents.py
```

### Step 2: Prepare the dataset

```bash
python prepare_dataset.py
```

### Step 3: Build the vector store

```bash
python build_vector_store.py
```

### Step 4: Ask questions

```bash
python ask.py
```

### Step 5: Run retrieval evaluation

```bash
python evaluation/retrieval_evaluate.py
```

### Step 6: Run complete RAG evaluation

```bash
python evaluation/evaluate.py
```

## Evaluation Methodology

The system was evaluated using 30 test questions.

Two primary metrics were used:

### 1. Retrieval Hit Rate

Measures the percentage of test questions for which at least one expected relevant document appears among the top 5 retrieved results.

### 2. Answer Faithfulness

Uses an LLM-based evaluator to assess whether generated answers are supported by the retrieved context.

## Experimental Results

| Metric | Result |
|---|---:|
| Total test questions | 30 |
| Retrieval Hit Rate | 100% |
| Answer Faithfulness | 100% |
| Fully completed evaluations | 30 |
| Incomplete evaluations | 0 |

The system achieved a 100% retrieval hit rate and 100% LLM-judged answer faithfulness on the current test dataset.

These results apply only to the selected test questions and do not establish universal answer accuracy.

## Challenges and Improvements

- Initial retrieval misses revealed gaps in document content and relevance labels.
- An incomplete Machine Learning model-selection document was expanded with explanatory content.
- A FastAPI question's expected relevant-document labels were corrected to match the actual source coverage.
- Gemini API rate limits required retry handling and delays during evaluation.
- Python import-path issues in the evaluation script were resolved by adding the project root to the Python path.

## Limitations

- Evaluation is based on a relatively small dataset of 30 questions.
- Faithfulness is assessed using an LLM judge rather than independent human evaluation.
- The same Gemini provider is used for answer generation and faithfulness judging, which may introduce evaluation bias.
- Retrieval hit rate does not measure ranking quality beyond the top-5 relevance check.
- A faithful answer is not necessarily factually correct if the retrieved source itself is incorrect.

## Future Improvements

- Expand the knowledge base and test-question dataset.
- Introduce independent human evaluation.
- Compare different embedding models and retrieval strategies.
- Experiment with reranking techniques.
- Evaluate additional metrics such as precision@k, recall@k, MRR, and answer relevance.
- Test performance on questions outside the current knowledge base.

## Responsible AI and Acknowledgements

Google Gemini API is used for answer generation and LLM-based faithfulness evaluation. AI assistance was used during project development, implementation, debugging, and documentation.

---

**RAG Answer Quality Lab**

*Retrieval, Generation, and Evaluation of Context-Grounded AI Answers.*