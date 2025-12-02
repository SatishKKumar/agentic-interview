import requests 
import json 
def run_llm(prompt): 
  response = requests.post( "http://localhost:11434/api/generate", 
                           json={ "model": "llama3.2:3b", "prompt": prompt, "stream": False } ).json() 
  return response["response"] 

def extract_questions_answers(transcript: str): 
  prompt = f""" You are a strict extraction engine. DO NOT answer. DO NOT explain. 
  DO NOT add text. ONLY extract Q&A pairs from the transcript. 
  RULES: - Extract ONLY questions explicitly asked by interviewer. - Extract ONLY answers spoken by candidate. - Do NOT create or guess missing content. 
  - Do NOT say "I don't see any text". - Do NOT output anything except JSON. - If nothing is found, 
  return []. 
  TRANSCRIPT: \"\"\"{transcript}\"\"\" 
  OUTPUT JSON ONLY: [ {{ "question": "<exact question>", "candidate_answer": "<exact answer>", "topic_keywords": ["keyword1", "keyword2"] }} ] """ 
  # output = run_llm(prompt) 
  
  output = run_llm(prompt) 
  # Try exact parse 
  try: 
    return json.loads(output) 
  except: 
  # Fix if model returned extra text 
    try: 
      cleaned = output[output.find("[") : output.rfind("]") + 1] 
      return json.loads(cleaned) 
    except: 
      return [] 