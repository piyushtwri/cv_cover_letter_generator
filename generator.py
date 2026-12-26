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

EXTRACT_JOB_INFO_PROMPT= """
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
        messages=[{"role": "system", "content":EXTRACT_JOB_INFO_PROMPT},
                  {"role": "user", "content":advert},],
        temperature=0,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)


EXTRACT_CV_PROMPT = """
Extract these details from the CV and return only valid JSON with these keys:
- candidate_name: string
- skills: list of short strings
- jobs: list of objects, each {"name": "", "skills": [], "description": "", "link": ""}
- projects: list of objects, each {"name": "", "skills": [], "description": "", "link": ""}
For jobs, name is the job title.
Use only what is in the CV, nothing from outside.
If something is missing, use an empty string, or an empty list for skills, jobs and projects.
Return only valid JSON 
"""
def extract_cv(cv_text):
    response = client.chat.completions.create(
        model =MODEL,
        messages =[{"role": "system", "content":EXTRACT_CV_PROMPT},
                  {"role": "user", "content":cv_text},] ,
        temperature=0,
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)



if __name__ == "__main__":
    with open("cv.txt", encoding="utf-8") as file:
        cv = extract_cv(file.read())
    print(len(cv["jobs"]), "jobs,", len(cv["projects"]), "projects")
    for item in cv["jobs"] + cv["projects"]:
        print("-", item["name"], item["skills"])
