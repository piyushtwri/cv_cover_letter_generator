from dotenv import load_dotenv
from groq import Groq
import os
import json

load_dotenv()

client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "openai/gpt-oss-120b"

def ask(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user", "content":prompt}],
        temperature=0,
    )
    return response.choices[0].message.content

EXTRACT_INSTRUCTIONS = """
Extract the job details from the advert and return only valid JSON with these keys:
- role: string
- company: string
- experience: string
- mandatory_skills: list of short strings
- desired_skills: list of short strings
- description: string, one or two sentences
Use only what the advert says, nothing from outside.
If something is missing, use an empty string, or an empty list for skills.
Return only valid JSON 
"""

def extract_job(advert):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content":EXTRACT_INSTRUCTIONS},
                  {"role": "user", "content":advert},],
        temperature=0,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)

if __name__=="__main__":
    # print(ask("In one sentence, what makes a good cover letter?"))
    advert = """Acme Health is hiring a Data Scientist in Pune.
    You will build time series models in Python and deploy them with Docker.
    Experience with LLMs is a plus."""
    print(extract_job(advert))
