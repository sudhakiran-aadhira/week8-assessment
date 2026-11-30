# Shipment Support Automation - Architecture

```mermaid
flowchart TD
    A["Customer"] --> B["Email"]
    B --> C["Email Integration"]
    C --> D["AI Agent"]

    D --> E["Identify Shipment ID"]
    E --> F["SQL Tool"]
    F --> G[("Shipment Database")]

    G --> H["Shipment Details"]
    H --> I["Rules Engine"]
    I --> J["AI Agent"]

    J --> K["Generate Email Draft"]
    J --> L["Check Jira Requirement"]

    L --> M["Jira Ticket Draft"]

    K --> N{"Human Approval"}
    M --> N

    N -->|Approved Email| O["Send Email"]
    N -->|Approved Ticket| P["Create Jira Ticket"]

    N -->|Rejected| Q["Manual Review"]

    D --> R["Audit Logs"]
    P --> R
    O --> R

    O --> S["Customer"]
```

## Architecture Explanation

1. Customer sends an email about a delayed shipment.
2. Email integration receives the email.
3. Agent identifies the shipment ID.
4. SQL tool retrieves shipment details.
5. Rules engine checks the shipment status.
6. Agent generates a response draft.
7. Jira ticket is prepared if required.
8. Human reviews and approves the actions.
9. Approved email is sent and approved Jira ticket is created.
10. Important actions are recorded in audit logs.

## Main Components

- Customer: Sends shipment questions.
- Email Integration: Receives emails.
- AI Agent: Understands customer questions.
- SQL: Retrieves shipment data.
- Rules Engine: Checks shipment conditions.
- Jira: Manages support tickets.
- Human Approval: Controls important actions.
- Audit Logs: Records system activity.