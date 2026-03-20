# Offline Customer Support Chatbot (Ollama + Llama 3.2)

## Overview

This project implements an offline customer support chatbot using the Llama 3.2 (3B) model via Ollama. It compares zero-shot and one-shot prompting techniques for handling e-commerce queries.

---

## Features

* Fully offline chatbot (no internet required after setup)
* Uses Ollama API for LLM inference
* Supports zero-shot and one-shot prompting
* Evaluates responses using a scoring system
* Generates structured results for analysis

---

## Project Structure

```
├── chatbot.py
├── prompts/
│   ├── zero_shot_template.txt
│   ├── one_shot_template.txt
├── eval/
│   └── results.md
├── report.md
├── setup.md
├── README.md
```

---

## How It Works

1. Loads customer queries
2. Applies zero-shot and one-shot prompts
3. Sends requests to Ollama API
4. Receives responses from Llama 3.2 model
5. Logs results in a structured format
6. Evaluates performance using scoring metrics

---

## Evaluation Metrics

* Relevance
* Coherence
* Helpfulness

---

## Conclusion

One-shot prompting provides better and more consistent responses compared to zero-shot prompting, demonstrating the importance of prompt engineering.

---

## Tech Stack

* Python
* Ollama
* Llama 3.2 (3B)
* Requests library
