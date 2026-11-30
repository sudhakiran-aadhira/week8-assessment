# Week 8 Assessment - Task 1
## Discovery and Data Audit

### Scenario

A logistics company has a support team that spends about 5 hours per day answering shipment delay questions from customers.

Shipment data is stored in a database and the company uses Jira for support tickets.

### Objective

The objective is to understand the client's problem, audit the shipment data, define the requirements, and decide the best technical approach.

### Files

- `discovery_questions.md` - 12 questions for the client discovery session
- `discovery_notes.md` - Notes from the 10-minute client discussion
- `data_audit.md` - Shipment data audit
- `requirements.md` - Input, output, accuracy, latency and error-handling requirements

### Key Requirements

- Reduce manual support effort
- Target at least 95% accuracy
- Response time should be less than 5 seconds
- Shipment data should be reasonably fresh
- Handle missing or invalid shipment data
- Handle database and Jira errors
- Protect customer information
- Do not store secrets or passwords in Git

### Solution Decision

The recommended solution is:

**SQL + Rules + Agent**

- SQL retrieves shipment information from the database.
- Rules handle predictable shipment-status logic.
- Agent understands the customer's natural-language question and selects the required tool.
- RAG is not required for the main shipment lookup because shipment data is structured and stored in a database.

### Expected Outcome

The solution should reduce repetitive manual work for the support team and provide faster, accurate shipment information to customers.

	
