# Shipment Data Audit

| Field | Details |
|---|---|
| Schema | Shipment database table |
| Main fields | shipment_id, order_id, customer_name, shipment_status, expected_delivery_date, actual_delivery_date, origin, destination, delay_reason, updated_at |
| Volume | Sample dataset: approximately 1,000 shipment records |
| Quality | Approximately 95% complete |
| Freshness | Shipment status should be updated regularly; target freshness is within 15 minutes |
| Access Method | SQL/database connection |
| PII Present | Yes - customer_name and potentially other customer-related information |
| Primary Owner | Shipment/database team |
| Consumer | Support team and POC application |

## Data Quality Findings

### Complete Data
Most shipment records contain the required shipment ID and status.

### Missing Data
Some records may have missing:

- actual_delivery_date
- delay_reason
- customer information

### Duplicate Data
shipment_id should be unique.

Duplicate shipment IDs should be checked before using the data.

### Invalid Data
The following should be validated:

- Invalid shipment IDs
- Invalid dates
- Invalid shipment status
- Missing required fields

### Freshness
Shipment status must be reasonably current because customers are asking for the latest shipment information.

### PII
Customer-related information may be present.

Only the minimum required customer information should be returned to support agents or customers.