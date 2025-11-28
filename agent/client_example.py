import asyncio
import httpx


async def main() -> None:
    base_url = "http://127.0.0.1:8000"

    async with httpx.AsyncClient(base_url=base_url, timeout=10.0) as client:
        # Step 1 health check
        health = await client.get("/health")
        print("Health:", health.json())

        # Step 2 submit an intent
        intent_payload = {
            "user_id": "user_123",
            "goal": "Swap 10 units of asset ABC into asset XYZ with low risk.",
            "asset_symbol": "ABC",
            "amount": 10.0,
            "risk_level": "low",
            "max_slippage_bps": 50,
            "deadline_seconds": 300,
        }

        intent_response = await client.post("/intents", json=intent_payload)
        intent_response.raise_for_status()
        plan = intent_response.json()
        print("Execution plan:", plan)

        # Step 3 execute settlement
        settlement_payload = {
            "plan_id": plan["plan_id"],
            "dry_run": False,
        }

        settlement_response = await client.post(
            "/settlements",
            json=settlement_payload,
        )
        settlement_response.raise_for_status()
        result = settlement_response.json()
        print("Settlement result:", result)


if __name__ == "__main__":
    asyncio.run(main())
