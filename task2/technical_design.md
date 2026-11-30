# Technical Design - Shipment Support Automation

## 1. Project Overview

### Problem

The logistics company's support team spends approximately 5 hours every day answering customer emails about shipment delays.

Shipment information is stored in a database, and Jira is used to manage support tickets.

### Proposed Solution

Build an AI-powered shipment support assistant using:

- SQL to retrieve shipment information.
- Rules to identify shipment status and delay conditions.
- Agent to understand customer questions and select the correct tools.
- Jira integration to create and track support tickets.
- Email integration to receive customer questions and prepare replies.

## 2. Goals and Non-Goals

### Goals

1. Automate repetitive shipment-status questions.
2. Retrieve accurate shipment information from the database.
3. Identify delayed shipments.
4. Generate customer-friendly email responses.
5. Create Jira tickets when human follow-up is required.
6. Reduce manual support effort by at least 50%.

### Non-Goals

1. Replace the complete customer support team.
2. Automatically issue refunds.
3. Modify shipment records.
4. Automatically send customer emails without approval.
5. Replace the existing Jira system.

## 3. Data Flow

1. Customer sends a shipment-related email.
2. Email integration receives the message.
3. Agent reads the question and identifies the shipment ID.
4. Agent calls the SQL tool.
5. SQL retrieves shipment information from the database.
6. Rules check the shipment status and delay reason.
7. Agent prepares a customer-friendly response.
8. If additional action is required, a Jira ticket is proposed.
9. Human support agent reviews and approves the response or ticket.
10. Approved response is sent to the customer.

## 4. System Components

| Component | Responsibility |
|---|---|
| Email Integration | Receive customer emails |
| Agent | Understand customer questions |
| SQL Tool | Retrieve shipment details |
| Rules Engine | Check shipment status and delay conditions |
| Jira Integration | Create and track support tickets |
| Audit Logger | Record system actions |
| Human Support Agent | Review and approve important actions |

## 5. Integrations

### Database Integration

- Connect to the shipment database using SQL.
- Retrieve shipment details using shipment_id.
- Use read-only database permissions.
- Validate required fields.

### Email Integration

- Receive customer shipment questions.
- Extract shipment IDs.
- Prepare customer response drafts.
- Send only after human approval.

### Jira Integration

- Check whether a support ticket is required.
- Prepare ticket details.
- Create tickets after approval.
- Track ticket status.

## 6. Security and Privacy

- Store passwords and API keys in environment variables.
- Never commit .env files to Git.
- Use secure database connections.
- Apply role-based access control.
- Use read-only access for shipment queries.
- Protect customer personal information.
- Mask sensitive information in logs.
- Maintain audit logs for important operations.

## 7. Evaluation Plan

The POC will be tested using 20 sample shipment questions.

| Metric | Target |
|---|---|
| Shipment information accuracy | >= 95% |
| Response time | < 5 seconds |
| Manual effort reduction | >= 50% |
| Correct shipment identification | >= 95% |
| Error handling | All tested failures handled safely |

Testing scenarios:

1. Valid shipment ID.
2. Invalid shipment ID.
3. Delayed shipment.
4. Delivered shipment.
5. Missing delay reason.
6. Database unavailable.
7. Jira unavailable.
8. Customer question without shipment ID.

## 8. Deployment Plan

### Development

- Develop the POC locally.
- Connect to sample shipment data.
- Configure Jira integration.

### Testing

- Test normal and failure scenarios.
- Verify accuracy and response time.
- Check security and approval workflows.

### Deployment

- Deploy the application to a secure environment.
- Configure environment variables.
- Enable monitoring and audit logging.
- Start with a small group of support agents.

## 9. Human Approval vs Automation

### Automatic Actions

- Receive customer emails.
- Identify shipment IDs.
- Retrieve shipment information.
- Check shipment status.
- Generate response drafts.
- Record audit logs.

### Human Approval Required

- Sending customer emails.
- Creating Jira tickets.
- Changing shipment information.
- Issuing refunds or making financial decisions.

The system must not perform sensitive actions without approval.

## 10. Three-Phase Roadmap

### Phase 1 - Pilot

- Build the basic POC.
- Connect sample shipment data.
- Test with a small group of support agents.
- Measure accuracy and response time.

### Phase 2 - Rollout

- Connect the actual shipment database.
- Integrate the production Jira environment.
- Enable email integration.
- Train support agents.
- Deploy to the support team.

### Phase 3 - Scale

- Support more shipment-related questions.
- Improve the agent using feedback.
- Add reporting and analytics.
- Expand automation to additional support workflows.

## 11. Conclusion

The proposed solution combines SQL, rules, an AI agent, email integration and Jira.

It will help the logistics company answer shipment questions faster, reduce repetitive manual work and improve customer support.

Human approval will remain mandatory for external customer communication and sensitive actions.