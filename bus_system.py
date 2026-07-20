import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client, Client
URL = "https://qktcocovodnztgpacvrv.supabase.co"
KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFrdGNvY292b2RuenRncGFjdnJ2Iiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc4NDQ2MjE2OCwiZXhwIjoyMTAwMDM4MTY4fQ.tbRKbxz1ICZ-C0M3WliKi5iw_dZWJQ4vUwqpn1pP03E"
supabase: Client = create_client(URL, KEY)
app = FastAPI()
class BookTicketRequest(BaseModel):
    passenger_name: str
    route: str

@app.post("/book-ticket")
async def book_bus_ticket(request: BookTicketRequest):
    fixed_price = 15.00 
    secure_code = "QR-" + str(uuid.uuid4())
    
    try:
        response = supabase.table("bus_tickets").insert({
            "passenger_name": request.passenger_name,
            "route_name": request.route,
            "ticket_price": fixed_price,
            "secure_qr_code": secure_code
        }).execute()
        return {
            "status": "Success",
            "message": "Ticket booked safely in the cloud!",
            "passenger": request.passenger_name,
            "route": request.route,
            "price_charged": f"${fixed_price}",
            "your_secure_ticket_code": secure_code
        }     
    except Exception as e:
        raise HTTPException(status_code=500, detail="Database error. Please try again.")
#python -m uvicorn main:app --reload' in terminal