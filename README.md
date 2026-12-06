# LeadOps AI

### Intelligent Lead Generation & Outreach Automation System

**Discover. Qualify. Engage. Automate.**

LeadOps AI is an AI-powered B2B lead generation and outreach automation system built using n8n. It automates business discovery, email extraction, AI-based lead qualification, personalized email drafting and approval-based outreach.

The system uses three coordinated workflows with human-in-the-loop approval, PostgreSQL execution locking, duplicate prevention and automated error handling.

## Features

- Automated business discovery using OpenStreetMap Overpass API
- Website scraping and business email extraction
- AI-powered lead scoring and prioritization
- Personalized outreach email generation
- Google Sheets lead management dashboard
- Human-in-the-loop approval
- Automated Gmail outreach
- Duplicate-send prevention
- Opt-out protection
- PostgreSQL concurrency control
- Automatic error recovery and operator notifications
- Email attempt tracking
- Scheduled workflow execution

## Technology Stack

| Technology                 | Purpose                               |
| -------------------------- | ------------------------------------- |
| n8n                        | Workflow orchestration                |
| Google Gemini              | AI qualification and email generation |
| OpenStreetMap Overpass API | Business discovery                    |
| JavaScript                 | Data processing and validation        |
| Google Sheets              | Lead management                       |
| Gmail API                  | Email delivery                        |
| PostgreSQL                 | Execution locking                     |
| SQL                        | Database management                   |
| Python                     | Workflow export sanitization          |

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

| Score  | Priority |
| ------ | -------- |
| 80–100 | High     |
| 50–79  | Medium   |
| 0–49   | Low      |

## Installation

1. Install n8n or create an n8n Cloud account.
2. Clone this repository.
3. Import the three JSON workflows from the workflows directory.
4. Configure Google Sheets, Gmail, Gemini and PostgreSQL credentials.
5. Execute database/setup.sql against your PostgreSQL database.
6. Create the required Google Sheets document and configure its document ID in the workflows.
7. Assign the Error Recovery Agent in the Approved Outreach Agent's workflow settings.
8. Configure the operator notification email address.
9. Test each workflow using sample data before publishing.
10. Publish the workflows after successful validation.

## Security and Reliability

- Human approval before outreach
- Ownership-based database locking
- Duplicate outreach prevention
- Opt-out list verification
- Error logging and notifications
- Sanitized public workflow exports
- Private credentials excluded from version control

## Responsible Usage

Use this system only for legitimate business outreach. Respect applicable privacy regulations, website access policies, email provider requirements and recipient opt-out requests.

## Limitations

- AI recommendations are based on available business information and may require manual verification.
- External API availability and usage limits may affect execution.
- Email delivery does not guarantee inbox placement.
- Credentials and external service configuration must be supplied by the operator.
- Self-hosted deployment requires additional configuration and testing.

## Future Enhancements

- Local AI model integration
- Self-hosted deployment using Docker
- Dedicated analytics dashboard
- CRM integration
- Email response tracking
- Advanced lead qualification
- Automated opt-out response processing

## Project Status

Core workflows implemented and tested in n8n Cloud.

Self-hosted deployment and public template validation are planned.

## Author

Mohammad Muneer Ahmed

Built with n8n, Google Gemini, PostgreSQL and intelligent workflow automation.
