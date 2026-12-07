# LeadOps AI

### Intelligent Lead Generation & Outreach Automation System

**Discover. Qualify. Engage. Automate.**

LeadOps AI is an AI-powered B2B lead generation and outreach automation system built using n8n. It automates business discovery, email extraction, AI-based lead qualification, personalized email drafting and approval-based outreach.

The system uses three coordinated workflows with human-in-the-loop approval, PostgreSQL execution locking, duplicate outreach protection and automated error handling.

LeadOps AI supports self-hosted deployment using Docker, PostgreSQL and n8n Community Edition without requiring an n8n Cloud subscription.

## Features

- Automated business discovery using OpenStreetMap Overpass API
- Website scraping and business email extraction
- AI-powered lead scoring and prioritization
- Personalized outreach email generation
- Google Sheets lead management dashboard
- Human-in-the-loop approval
- Automated Gmail outreach
- Duplicate-send protection
- Opt-out protection
- PostgreSQL concurrency control
- Automatic error recovery and operator notifications
- Email attempt tracking
- Scheduled workflow execution
- Self-hosted Docker deployment
- Persistent database and workflow storage
- Automatic container restart
- Manual database and configuration backups

## Technology Stack

| Technology | Purpose |
|---|---|
| n8n Community Edition | Workflow orchestration |
| Docker | Containerization |
| Docker Compose | Multi-container deployment |
| Google Gemini | AI qualification and email generation |
| OpenStreetMap Overpass API | Business discovery |
| JavaScript | Data processing and validation |
| Google Sheets | Lead management |
| Gmail API | Email delivery |
| PostgreSQL 16 | Persistent database and execution locking |
| SQL | Database management |
| Python | Workflow export sanitization |

## System Architecture

[View System Architecture](docs/architecture.md)

## Workflow 1: Lead Discovery Agent

Discovers businesses, extracts public business email addresses, removes duplicate leads, evaluates potential automation opportunities and generates personalized outreach drafts.

![Lead Discovery Agent](screenshots/lead-discovery.png)

## Workflow 2: Approved Outreach Agent

Processes manually approved leads, checks eligibility and opt-out records, prevents overlapping executions and sends outreach emails through Gmail.

![Approved Outreach Agent](screenshots/approved-outreach.png)

## Workflow 3: Error Recovery Agent

Handles workflow failures, attempts ownership-based database lock cleanup and sends diagnostic notifications to the operator.

![Error Recovery Agent](screenshots/error-recovery.png)

## Lead Management Dashboard

Google Sheets acts as the centralized dashboard for business information, AI analysis, lead scores, outreach drafts, approval status and delivery tracking.

![Lead Dashboard](screenshots/lead-dashboard.png)

## Email Delivery

![Email Delivery](screenshots/email-delivery.png)

## Successful Execution

![Successful Execution](screenshots/execution-success.png)

## Error Notification

![Error Notification](screenshots/error-notification.png)

## AI Lead Scoring

| Score | Priority |
|---|---|
| 80–100 | High |
| 50–79 | Medium |
| 0–49 | Low |

## Self-Hosted Deployment

### Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose
- Git
- Google Cloud OAuth credentials
- Google Gemini API key
- Active internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/MDMuneerAhmed-creator/LeadOps-AI.git
cd LeadOps-AI
```

### 2. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Configure a secure PostgreSQL password and n8n encryption key.

Keep these values private and preserve the encryption key for future recovery.

### 3. Start Docker Containers

```bash
docker compose up -d
```

Verify container status:

```bash
docker compose ps
```

The deployment includes:

| Container | Purpose |
|---|---|
| leadops-n8n | Workflow automation engine |
| leadops-postgres | Persistent database and execution locking |

The PostgreSQL initialization script automatically creates the workflow locking table when initializing a new database volume.

### 4. Access n8n

Open:

```
http://localhost:5678
```

Create a local owner account.

### 5. Import Workflows

Import the three JSON files from the `workflows` directory:

- LeadOps AI - Lead Discovery Agent
- LeadOps AI - Approved Outreach Agent
- LeadOps AI - Error Recovery Agent

### 6. Configure Credentials

Configure the following credentials inside n8n:

- Google Sheets OAuth2
- Google Sheets Trigger OAuth2
- Gmail OAuth2
- Google Gemini API
- PostgreSQL

For the Docker-based PostgreSQL connection, use:

| Setting | Value |
|---|---|
| Host | postgres |
| Port | 5432 |
| Database | leadops |
| User | leadops |
| Password | Value configured in `.env` |
| SSL | Disabled for the internal Docker connection |

### 7. Configure Google Sheets

Create the required Google Sheets document and update the document IDs in the imported workflows.

Configure the lead management and opt-out sheets according to the workflow requirements.

### 8. Configure Error Recovery

Publish the Error Recovery Agent and assign it as the error workflow for both the Lead Discovery Agent and Approved Outreach Agent.

Configure the operator notification email address.

### 9. Test and Publish

- Test business discovery and AI lead qualification.
- Verify Google Sheets data insertion.
- Test outreach using a controlled spreadsheet and your own email address.
- Verify duplicate outreach protection.
- Verify PostgreSQL lock acquisition and release.
- Test automatic error recovery.
- Publish the production workflows after successful validation.

Do not run cloud and local outreach workflows simultaneously against the same production spreadsheet.

## Infrastructure Architecture

```mermaid
flowchart TD
    A[Local Host Machine] --> B[Docker Engine]
    B --> C[n8n Community Edition]
    B --> D[PostgreSQL Database]
    C <--> D
    C --> E[Lead Discovery Agent]
    C --> F[Approved Outreach Agent]
    C --> G[Error Recovery Agent]
    E --> H[OpenStreetMap Overpass API]
    E --> I[Google Gemini]
    E <--> J[Google Sheets]
    F <--> J
    F --> K[Gmail API]
    G --> K
```

## Infrastructure Features

- Docker-based deployment
- Persistent PostgreSQL storage
- Persistent n8n storage
- Database initialization through SQL
- Automatic container restart policies
- PostgreSQL health checks
- Localhost-only n8n access
- Environment-based secret configuration
- Execution history pruning
- Asia/Kolkata timezone configuration
- Manual database and configuration backups

## Health Monitoring

Verify n8n availability:

```bash
curl http://localhost:5678/healthz
```

Expected response:

```json
{"status":"ok"}
```

Monitor container resource consumption:

```bash
docker stats --no-stream
```

## Resource Consumption

Observed during a local deployment test:

| Container | Memory Usage |
|---|---|
| n8n | 499.4 MiB |
| PostgreSQL | 60.53 MiB |
| Combined | Approximately 560 MiB |

Actual resource consumption varies with workflow activity and workload size.

## Security and Reliability

- Human approval before outreach
- Ownership-based database locking
- Duplicate outreach risk reduction
- Opt-out list verification
- Error logging and notifications
- Sanitized public workflow exports
- Private credentials excluded from version control
- Localhost-only service exposure
- Persistent database storage
- Automatic container restart
- Private backup management

Never commit `.env`, OAuth client secrets, API keys, database backups or production credential exports to version control.

## Backup and Recovery

The deployment supports manual backups of:

- PostgreSQL database
- n8n persistent data
- Environment configuration
- Docker Compose configuration

Private backups are excluded from version control.

Store encrypted backup copies separately from the host machine.

Full backup restoration testing and automated backup scheduling remain planned enhancements.

## Responsible Usage

Use this system only for legitimate business outreach. Respect applicable privacy regulations, website access policies, email provider requirements and recipient opt-out requests.

## Limitations

- AI recommendations are based on available business information and may require manual verification.
- External API availability and usage limits may affect execution.
- Email delivery does not guarantee inbox placement.
- Database locking reduces duplicate outreach risk but does not guarantee exactly-once email delivery.
- Credentials and external service configuration must be supplied by the operator.
- The host machine must remain powered on and connected to the internet.
- Google OAuth credentials in Testing mode generally require reconnection every seven days.
- Self-hosted infrastructure does not eliminate external API quotas or potential provider charges.
- Full production cutover and backup restoration validation remain outstanding.

## Future Enhancements

- Local AI model integration using Ollama
- Dedicated analytics dashboard
- CRM integration
- Email response tracking
- Advanced lead qualification
- Automated opt-out response processing
- Automated encrypted backups
- Stale execution lock recovery
- Long-term OAuth credential management
- Centralized infrastructure monitoring
- Version-pinned Docker deployments

## Project Status

| Component | Status |
|---|---|
| Lead Discovery Agent | Implemented and tested |
| Approved Outreach Agent | Implemented and tested; further safety validation pending |
| Error Recovery Agent | Implemented and tested |
| n8n Cloud deployment | Previously tested |
| Self-hosted Docker deployment | Operational |
| PostgreSQL integration | Operational |
| Manual backups | Implemented |
| Automated backups | Planned |
| Permanent OAuth configuration | Pending |
| Production cutover validation | Pending |

LeadOps AI has been migrated from n8n Cloud to a locally hosted n8n Community Edition environment using Docker and PostgreSQL.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Author

Mohammad Muneer Ahmed

Built with n8n, Docker, Google Gemini, PostgreSQL and intelligent workflow automation.