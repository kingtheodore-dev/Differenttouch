"""Optional placeholder only. Deploy separately; GitHub Pages cannot run Python."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Alishaan Search Adapter")

class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=160)

@app.post("/search")
def search(request: SearchRequest):
    # Connect a real catalogue/search index here. Never trust client prices or stock.
    return {"query": request.query, "product_ids": [], "mode": "placeholder"}
