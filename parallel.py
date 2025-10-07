from fastapi import FastAPI
import httpx #Call other APIs from your agent.
import asyncio #Handle multiple tasks in parallel (faster agents).

app = FastAPI() #Build and serve your AI agent as an API (like backend).

async def fetch_url(client, url):
    try:
        r = await client.get(url, timeout=10.0)
        return r.json()
    
    except httpx.RequestError as e:
        return {"error_" : f"Request fila for {url}: {e}"}



@app.get('/parallel')
async def get_parallel():
    urls = [
        "https://api.ipify.org?format=json",
        "https://httpbin.org/get"
    ]

    async with httpx.AsyncClient() as client:
        tasks = [fetch_url(client, url) for url in urls]
        #They’re all executed in parallel when you pass them into:
        results = await asyncio.gather(*tasks)
        
        #asyncio.gather runs all those coroutines concurrently.
        #Each coroutine makes a request with the same httpx.AsyncClient.
        #Once all finish, results is a list of their returned JSON responses.

        return {"results" : results}





   
