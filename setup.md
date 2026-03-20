# Setup Instructions

Follow these steps to run the Offline Customer Support Chatbot.

---

## 1. Install Ollama

Download and install Ollama from the official website.

Verify installation:

```
ollama --version
```

---

## 2. Pull the Model

```
ollama pull llama3.2:3b
```

---

## 3. Start Ollama

Make sure Ollama is running in the background.

---

## 4. Create Virtual Environment (Optional)

```
python -m venv venv
```

Activate:

* Windows:

```
venv\Scripts\activate
```

* Linux/Mac:

```
source venv/bin/activate
```

---

## 5. Install Dependencies

```
pip install requests
```

---

## 6. Run the Chatbot

```
python chatbot.py
```

---

## 7. Output

Results will be saved in:

```
eval/results.md
```
