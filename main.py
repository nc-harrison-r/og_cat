'''This module is the entrypoint for the `Cat's Rare Treasures` FastAPI app.'''
from fastapi import FastAPI, HTTPException
from db.connection import connect_to_db
from pg8000.native import identifier, literal

app = FastAPI()

@app.get("/api/shops")
def get_shops():

    db = connect_to_db()
    
    shops = db.run("SELECT * FROM shops;")
    db.close()
    columns = [column["name"] for column in db.columns]
    formatted_shops = [dict(zip(columns, shop)) for shop in shops]
    return formatted_shops

