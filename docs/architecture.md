# WAP3 MVP Architecture

The MVP follows a simple but realistic architecture for agent payments.

- Agents send EscrowIntent payloads to the backend
- The backend compiles these intents into deterministic ExecutionPlan objects
- A settlement engine executes a simulated escrow transfer and returns a receipt
- A proof store module is responsible for persisting receipts for later verification

In the full system, the settlement engine will call chain specific connectors
for Sui and other chains, and the proof store will persist receipts to Walrus.
