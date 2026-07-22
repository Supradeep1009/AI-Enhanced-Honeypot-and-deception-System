import asyncio
import websockets
import sys
import httpx

async def test_connection():
    # Test HTTP first
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.get("http://localhost:8000/")
            print(f"GET /: {resp.status_code} {resp.text}")
            
            resp = await client.get("http://localhost:8000/openapi.json")
            if resp.status_code == 200:
                print("OpenAPI found.")
            else:
                print(f"OpenAPI not found: {resp.status_code}")
    except Exception as e:
        print(f"HTTP failed: {e}")

    # Test WS
    uri = "ws://localhost:8000/live"
    print(f"Connecting to {uri}...")
    try:
        async with websockets.connect(uri) as websocket:
            print("Connected successfully!")
            await websocket.send("Test message")
            print("Sent test message")
            await asyncio.sleep(1)
            print("Closing connection")
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(test_connection())
