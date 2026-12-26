from dotenv import load_dotenv
from groq import Groq
import os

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

if __name__=="__main__":
    print(ask("In one sentence, what makes a good cover letter?"))
