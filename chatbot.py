import requests

# -------------------------------
# CONFIGURATION
# -------------------------------
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# -------------------------------
# FUNCTION TO CALL OLLAMA
# -------------------------------
def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return response.json().get("response", "").strip().replace("\n", " ")
    except Exception as e:
        print("Error:", e)
        return "Error getting response"


# -------------------------------
# LOAD PROMPT TEMPLATES
# -------------------------------
def load_template(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


zero_shot_template = load_template("prompts/zero_shot_template.txt")
one_shot_template = load_template("prompts/one_shot_template.txt")


# -------------------------------
# YOUR 20 CUSTOMER QUERIES
# -------------------------------
queries = [
    "My order is delayed, what should I do?",
    "How can I track my order?",
    "I want to return my product",
    "My payment was deducted but order not confirmed",
    "How do I cancel my order?",
    "I received a damaged product",
    "My discount code is not working",
    "When will my order be delivered?",
    "How can I change my delivery address?",
    "I got wrong item in my order",
    "How do I contact customer support?",
    "Can I exchange my product?",
    "What is your return policy?",
    "I forgot my account password",
    "How to update my profile details?",
    "My refund is not processed yet",
    "Is cash on delivery available?",
    "How do I apply coupon code?",
    "Can I reschedule delivery?",
    "Why was my order cancelled?"
]


# -------------------------------
# MAIN EXECUTION
# -------------------------------
with open("eval/results.md", "w", encoding="utf-8") as file:

    # TABLE HEADER (IMPORTANT)
    file.write("| Query # | Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
    file.write("|---------|--------|----------|------------------|------------------|-------------------|\n")

    for i, query in enumerate(queries, start=1):
        print(f"Processing Query {i}...")

        # ZERO-SHOT
        zero_prompt = zero_shot_template.replace("{query}", query)
        zero_response = query_ollama(zero_prompt)

        # ONE-SHOT
        one_prompt = one_shot_template.replace("{query}", query)
        one_response = query_ollama(one_prompt)

        # CLEAN RESPONSE (avoid table breaking)
        zero_response = zero_response.replace("|", " ")
        one_response = one_response.replace("|", " ")

        # WRITE TABLE ROWS (leave score blank for manual evaluation)
        file.write(f"| {i} | Zero-Shot | {zero_response} |  |  |  |\n")
        file.write(f"| {i} | One-Shot  | {one_response} |  |  |  |\n")

print("✅ Done! Results saved in eval/results.md")