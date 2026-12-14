# Failure Analysis Report – RAG Answer Quality Lab

## 1. Project Overview

RAG Answer Quality Lab is a Retrieval-Augmented Generation system that retrieves relevant information from a custom knowledge base and generates context-grounded answers using Google Gemini. The system uses Sentence Transformers for embeddings and FAISS for vector similarity search.

The evaluation was conducted using 30 test questions covering Python, FastAPI, Machine Learning, and Software Engineering.

## 2. Initial Problems Identified

During the initial retrieval evaluation, the system achieved a retrieval hit rate of **93.33% (28 out of 30 questions)**. Two questions were identified as retrieval misses:

- **Question 17:** How are Python type annotations used in FastAPI?
- **Question 20:** What is the purpose of model selection in machine learning?

### Failure 1: Incomplete FastAPI document coverage

The expected relevant document for Question 17 was initially labelled as `fastapi_first_steps`. However, inspection showed that clearer explanations of Python type annotations were available in `fastapi_introduction`, `fastapi_path_parameters`, and `fastapi_request_body`.

**Resolution:** The expected relevant-document labels were corrected to reflect the actual source coverage. This improved the accuracy of the evaluation ground truth.

### Failure 2: Insufficient Machine Learning content

The original `ml_model_selection.txt` document contained mainly headings and a table of contents rather than sufficient explanatory content. Consequently, the retriever could not reliably find information to answer Question 20.

**Resolution:** The document was expanded with explanations of model selection, training and validation data, cross-validation, hyperparameter tuning, search strategies, evaluation metrics, and overfitting. The dataset and FAISS vector store were then rebuilt.

## 3. API and Implementation Challenges

- **Gemini API rate limits:** Some evaluation attempts encountered HTTP 429 quota errors. Retry handling, waiting periods, and delays between questions were used to manage rate limits.
- **Python import error:** The evaluation script initially failed with `ModuleNotFoundError: No module named 'app'`. The project root was added to Python's import path using `sys.path`.
- **Evaluation reliability:** Results were saved in JSON and CSV formats to preserve question-level evaluation details and summary metrics.

## 4. Final Evaluation Results

After implementing the improvements, the complete evaluation was successfully executed on all 30 questions.

| Metric | Initial | Final |
|---|---:|---:|
| Retrieval Hit Rate | 93.33% | 100.00% |
| Answer Faithfulness | 100.00% | 100.00% |
| Completed Questions | 30 | 30 |
| Incomplete Questions | 0 | 0 |

The final retrieval evaluation recorded 30 hits and zero misses. All 30 generated answers were judged faithful to their retrieved context.

**Note:** The retrieval improvement resulted from both a genuine knowledge-base content improvement for Question 20 and a correction to the expected relevance labels for Question 17. Therefore, the entire improvement should not be attributed solely to the retrieval algorithm.

## 5. Limitations

- The evaluation dataset contains only 30 questions and may not represent all possible user queries.
- Faithfulness is evaluated using an LLM judge rather than independent human verification.
- The same Gemini provider is used for generation and evaluation, which may introduce evaluator bias.
- A faithful answer is not necessarily factually correct if its supporting source is incorrect.
- Retrieval Hit Rate only checks whether at least one expected document appears in the top five results; it does not fully measure ranking quality.

## 6. Lessons Learned

This project demonstrated that RAG answer quality depends on more than the generation model. Document quality, chunking, relevance labels, retrieval performance, and evaluation methodology all influence the final results.

The improvements highlighted the importance of maintaining a sufficiently informative knowledge base and validating evaluation ground truth before interpreting performance metrics.

## Conclusion

The project successfully implemented a complete RAG pipeline and evaluated it using 30 test questions. After addressing the identified document-content, relevance-label, API, and implementation issues, the system achieved a **100% retrieval hit rate and 100% LLM-judged answer faithfulness** on the final test set. These results demonstrate successful performance on the selected dataset, while further testing and independent evaluation are needed to establish broader reliability.