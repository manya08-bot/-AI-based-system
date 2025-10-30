import openai
# OR: from transformers import pipeline for local model

def load_summary():
    with open("../evaluation/summarization/summary.txt") as f:
        summary = f.read()
    return summary

def openai_response(user_query):
    summary_knowledge = load_summary()
    prompt = (f"Customer Feedback Summary:\n{summary_knowledge}\n"
              f"User Query: {user_query}\n"
              "Give a helpful, actionable answer and suggest ways to improve customer satisfaction.")
    openai.api_key = "YOUR_OPENAI_API_KEY"
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=150)
    return response.choices[0].text.strip()
