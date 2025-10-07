from fastapi import FastAPI
import requests
import httpx
import asyncio

app = FastAPI()

@app.get('/')
def read_root():
    return {"message": "Hello Agent!"}

@app.get("/sync-ip")
def get_ip_sync():
    r = requests.get("https://api.ipify.org?format=json", timeout=10)
    return {"source" : "requests (sync)", "data": r.json()}


def get_ip():
    r = httpx.get("https://api.ipify.org?format=json")
    return r.json()
print(get_ip())

async def get_ip_with_async():
    async with httpx.AsyncClient() as client:
        r = await client.get("https://api.ipify.org?format=json")
        return r.json()
    
@app.get("/async-ip")
async def get_ip_endpoint():
    return await get_ip_with_async()