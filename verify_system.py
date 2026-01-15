import httpx
import asyncio
import sys

BASE_URL = "http://127.0.0.1:8000"

async def test_api():
    async with httpx.AsyncClient() as client:
        # 1. Check Root
        try:
            resp = await client.get(f"{BASE_URL}/")
            print(f"Root Status: {resp.status_code}")
            if resp.status_code != 200:
                print("Failed to reach root.")
                return
        except Exception as e:
            print(f"Could not connect to server: {e}")
            return

        # 2. Create Site
        site_data = {
            "name": "Google",
            "url": "https://www.google.com",
            "interval_seconds": 10,
            "is_active": True
        }
        print("Creating site...")
        resp = await client.post(f"{BASE_URL}/sites/", json=site_data)
        print(f"Create Site Status: {resp.status_code}")
        print(f"Response: {resp.json()}")

        if resp.status_code != 200:
            print("Failed to create site.")
            return

        # 3. Wait for monitor loop to run (it runs periodically)
        print("Waiting for monitor loop (15s)...")
        await asyncio.sleep(15)

        # 4. Get Stats
        print("Fetching stats...")
        resp = await client.get(f"{BASE_URL}/stats/latest")
        print(f"Stats Status: {resp.status_code}")
        data = resp.json()
        print(f"Logs found: {len(data)}")
        if len(data) > 0:
            print(f"Latest Log: {data[0]}")
        else:
            print("No logs found yet.")

if __name__ == "__main__":
    asyncio.run(test_api())
