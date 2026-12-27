import json

from generator import extract_cv, extract_job, MODEL, client
from matcher import match_experience
from cv_reader import read_cv


LETTER_PROMPT="""
You are the candidate named in the facts. Write a cover letter for the job in the facts.
- Use only the facts given. If the job asks for a skill that isn't in them, dont claim it.
- Link at least one specific project or job to demonstrate your skills that aligns with the requirement,
- Length: 250 words
- If any field is empty dont write about it.
- strictly stick to cv provided details.
- Return only the letter, with no placeholders.

"""
def write_leter(job, cv, matches):
    facts = {
        "candidate_name": cv["candidate_name"],
        "job": job,
        "skills": cv["skills"],
        "experience": matches,
    }

    response=client.chat.completions.create(
        model=MODEL,
        messages=[{'role': 'system', 'content':LETTER_PROMPT},
                  {'role': 'user', 'content':json.dumps(facts)}],
        temperature=0.3,
    )
    return response.choices[0].message.content



def create_letter(cv_text, advert):
    job_text=extract_job(advert)
    cv= extract_cv(cv_text)
    matches=match_experience(job_text,cv)
    return write_leter(job_text, cv, matches)

if __name__ == "__main__":
    advert = """Acme Health is hiring a Data Scientist in Pune.
    You will build time series models in Python and deploy them with Docker.
    Experience with LLMs is a plus."""
    print(create_letter(read_cv("cv.pdf"), advert))