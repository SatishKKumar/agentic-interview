import requests
import json

def run_llm(prompt: str, model: str = "llama3.2:3b"):
    """
    Sends a prompt to a local Ollama LLM server and returns the text output.

    Args:
        prompt (str): The prompt to send to the LLM.
        model (str): The model name to use (e.g., "llama3.2:3b", "phi3:mini").

    Returns:
        str: The LLM-generated text output.
    """
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False  
            },
            timeout=120  # timeout in seconds
        )
        response.raise_for_status()  
        data = response.json()
        return data.get("response", "")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] LLM request failed: {e}")
        return ""
    except json.JSONDecodeError as e:
        print(f"[ERROR] Failed to decode LLM response: {e}")
        return ""
    
def compare_answer_with_knowledge(question, candidate_answer, llm_model="llama3.2:3b", search_model="phi3:mini"):
    """
    Compares candidate's answer with factual knowledge retrieved by LLM.
    Returns a dictionary with rating (0-10) and explanation.
    """
    knowledge_prompt = f"""
Search the internet and summarize factual knowledge for the following question:

Question: {question}
"""
    knowledge_summary = run_llm(knowledge_prompt, model=search_model)

    compare_prompt = f"""
You are an expert interviewer. Compare the candidate's answer with factual knowledge.

Question: {question}
Candidate Answer: {candidate_answer}
Factual Knowledge: {knowledge_summary}

Tasks:
- Rate correctness (0-10)
- Rate completeness (0-10)
- Provide a short explanation of the score
Return ONLY JSON in the format:
{{
    "correctness": <0-10>,
    "completeness": <0-10>,
    "explanation": "<short explanation>"
}}
"""

    comparison = run_llm(compare_prompt, model=llm_model)

    try:
        return json.loads(comparison)
    except:
        try:
            cleaned = comparison[comparison.find("{") : comparison.rfind("}") + 1]
            return json.loads(cleaned)
        except:
            return {"correctness": 0, "completeness": 0, "explanation": "Failed to parse LLM output"}


def llm_search(query: str, model: str = "phi3:mini"):
    """
    Simulates a web search using an LLM.
    Returns a factual knowledge summary for a given question.
    """
    prompt = f"""
Search the internet for the following question and summarize key facts:

Question: {query}
"""
    summary = run_llm(prompt, model=model)
    return summary