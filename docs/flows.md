# WAP3 MVP Flows

## Basic agent flow

1. Agent constructs an EscrowIntent from the user request
2. Agent calls `POST /intents` with the intent payload
3. Backend returns an ExecutionPlan with normalized fields and steps
4. Agent inspects the plan and may ask the user to confirm
5. Agent calls `POST /settlements` with the plan identifier
6. Backend executes a simulated settlement and issues a receipt identifier
7. Agent records the receipt identifier as a proof of completion

The same pattern will later be used when settlement is performed on chain.
