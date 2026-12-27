import uuid
import chromadb

client= chromadb.EphemeralClient()


def match_experience(job, cv, count=3):
    items= cv["jobs"] + cv["projects"]
    if not items:
        return []
    name = f"cv-{uuid.uuid4()}"
    collection=client.create_collection(name)
    try:
        collection.add(
            ids=[str(num) for num in range(len(items))],
            documents=[f"{item['name']}. {','.join(item['skills'])}. {item['description']}"
            for item in items],
        )   
        asked_skills=job['mandatory_skills']+job['desired_skills']
        query = job["role"] + ", " + ", ".join(asked_skills)
        result= collection.query(query_texts=[query], n_results=min(count, len(items)))
    finally:
        client.delete_collection(name)
    return [items[int(num)] for num in result["ids"][0]]

if __name__ == "__main__":
    job = {
        "role": "NLP Engineer",
        "mandatory_skills": ["Python", "LLMs"],
        "desired_skills": ["vector databases"],
    }
    cv = {
        "jobs": [{"name": "Retail Analyst", "skills": ["Excel", "SQL"], "description": "Weekly sales reports"}],
        "projects": [
            {"name": "PDF question answering", "skills": ["RAG", "Chroma"], "description": "Chatbot over documents"},
            {"name": "House price model", "skills": ["regression"], "description": "Predicts prices"},
        ],
    }
    for item in match_experience(job, cv, count=2):
        print("-", item["name"])