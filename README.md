# CV and Cover Letter Generator

Upload a CV and paste a job advert to get a cover letter based only on what the CV says.

**Try it:** [live demo](https://cover-letter-186060736525.asia-south1.run.app/docs) (open POST /letter, choose "Try it out", and use `examples/sample_cv.txt`)

## How it works

```mermaid
flowchart LR
    A[CV file] --> B[Extract jobs and projects]
    C[Job advert] --> D[Extract requirements]
    B --> E[Find closest experience with Chroma]
    D --> E
    E --> F[Write letter with LLM]
```

## Built with
FastAPI, Chroma, gpt-oss-120b on Groq, Docker, Google Cloud Run, Secret Manager

## Design choices
- ## Design choices
- **Only the closest experience goes into the letter.** The three jobs or projects nearest to the advert are retrieved, so the letter speaks to the job's requirements instead of repeating the whole CV.
- **No LangChain in the rebuild.** The app makes three simple model calls, so calling the API directly means fewer dependencies and code that is easier to follow.
- **Reducing false claims.** The prompt tells the model to use only the extracted facts and leave out missing skills. I added these rules after early tests produced details that weren't in the CV or advert. This lowers the risk but doesn't remove it.

## Run it locally
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. `uvicorn main:app --reload`, then open http://127.0.0.1:8000/docs

## Limits
- Always read the letter before sending it. The model can still make mistakes.
- Scanned PDFs and tables in Word files aren't read.
- CV text is sent to Groq. The app doesn't save it.
- The job advert has to be pasted as text. Reading it from a public link is a possible next step.

## History
First built in October 2024 with Streamlit and LangChain. Rebuilt in December 2026 as a deployed API.