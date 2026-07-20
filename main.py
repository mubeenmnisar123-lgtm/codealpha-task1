import hashlib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client, Client

URL = "https://qktcocovodnztgpacvrv.supabase.co"
KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFrdGNvY292b2RuenRncGFjdnJ2Iiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc4NDQ2MjE2OCwiZXhwIjoyMTAwMDM4MTY4fQ.tbRKbxz1ICZ-C0M3WliKi5iw_dZWJQ4vUwqpn1pP03E"

supabase: Client = create_client(URL, KEY)
app = FastAPI()

class DataPayload(BaseModel):
    content: str

def generate_hash(text: str) -> str:
    # Generates a unique signature to identify duplicate data
    return hashlib.sha256(text.strip().encode('utf-8')).hexdigest()

def is_false_positive(text: str) -> bool:
    # Classifies and filters out junk or invalid test data
    cleaned = text.strip().lower()
    invalid_keywords = ["test", "null", "undefined", "", "placeholder"]
    if len(cleaned) < 3 or cleaned in invalid_keywords:
        return True
    return False 
@app.post("/insert-data")
async def insert_unique_data(payload: DataPayload):
    # 1. Validation check for false positives
    if is_false_positive(payload.content):
        raise HTTPException(status_code=400, detail="Data classified as false positive.")
    
    # 2. Generate unique hash to detect redundancy
    data_hash = generate_hash(payload.content)
    
    try:
        # 3. Append only unique data entries
        response = supabase.table("processed_data").insert({
            "data_content": payload.content.strip(),
            "data_hash": data_hash
        }).execute()
        
        return {"status": "Success", "message": "Unique data appended safely.", "data": response.data}
        
    except Exception as e:
        # 4. Prevent duplicate database addition
        if "duplicate key" in str(e).lower():
            raise HTTPException(status_code=409, detail="Redundant data blocked from entering database.")
        raise HTTPException(status_code=500, detail=str(e))
#'python -m uvicorn main:app --reload' in terminal