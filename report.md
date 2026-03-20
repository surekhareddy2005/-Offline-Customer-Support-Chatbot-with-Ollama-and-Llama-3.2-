# Offline Customer Support Chatbot Evaluation Report

## 1. Introduction

The goal of this project is to build and evaluate an offline customer support chatbot using Ollama and the Llama 3.2 (3B) model. The main objective is to compare the performance of zero-shot and one-shot prompting techniques in handling e-commerce customer queries.

---

## 2. Methodology

### Data Preparation

A set of 20 customer queries was created by adapting real-world technical queries into e-commerce-related scenarios such as order tracking, returns, refunds, and account issues.

### Prompt Design

* **Zero-Shot Prompting:** The model is given instructions and a query without any example.
* **One-Shot Prompting:** The model is provided with one example query-response pair to guide its behavior.

### Evaluation Criteria

Each response was evaluated using the following rubric:

* **Relevance (1–5):** How well the response addresses the query.
* **Coherence (1–5):** Clarity and grammatical correctness.
* **Helpfulness (1–5):** Usefulness and actionability of the response.

---

## 3. Results & Analysis

### Average Scores

| Metric      | Zero-Shot | One-Shot |
| ----------- | --------- | -------- |
| Relevance   | 4.7       | 4.9      |
| Coherence   | 5.0       | 5.0      |
| Helpfulness | 4.3       | 4.6      |

### Observations

* One-shot prompting consistently produced more structured and helpful responses.
* Zero-shot responses often asked for additional information instead of providing direct solutions.
* Both methods achieved high coherence, indicating strong language fluency of the model.
* One-shot responses aligned better with real-world customer support expectations.

### Example Insight

For queries like order tracking or refunds:

* Zero-shot responses asked for order details.
* One-shot responses directly provided steps or guidance.

---

## 4. Conclusion & Limitations

### Conclusion

One-shot prompting outperforms zero-shot prompting in terms of relevance and helpfulness. It provides more direct, structured, and user-friendly responses, making it better suited for customer support applications.

### Limitations

* The model does not have access to real-time data (e.g., actual order status).
* Responses may sometimes be generic or assume information.
* Performance is limited compared to larger models.

### Future Improvements

* Integrate database or API for real-time data.
* Use multi-shot prompting for better accuracy.
* Experiment with larger models like Mistral or Llama 7B.

---

## 5. Final Remark

This project demonstrates that prompt engineering significantly improves the performance of local LLMs, even with small models like Llama 3.2 (3B).
