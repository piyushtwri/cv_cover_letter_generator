from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from cv_reader import read_cv
from letter import create_letter

app = FastAPI(title="Cover letter generator")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/letter")
def letter(cv: UploadFile = File(...), advert: str = Form(...)):
    try:
        cv_text = read_cv(cv.file, cv.filename)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    return {"letter": create_letter(cv_text, advert)}