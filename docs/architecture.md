# LeadOps AI - System Architecture

```mermaid
flowchart TD
    A[Daily Schedule Trigger] --> B[OpenStreetMap Overpass API]
    B --> C[Business Discovery]
    C --> D[Website Scraping]
    D --> E[Email Extraction]
    E --> F[Duplicate Prevention]
    F --> G[Google Gemini AI]
    G --> H[Lead Qualification and Email Drafting]
    H --> I[Google Sheets Dashboard]
    I --> J{Human Approval}
    J -->|Pending| K[Wait for Approval]
    J -->|Approved| L[PostgreSQL Execution Lock]
    L --> M[Opt-Out and Eligibility Checks]
    M --> N[Mark as Processing]
    N --> O[Gmail Outreach]
    O -->|Success| P[Update Sent Status]
    O -->|Failure| Q[Record Error]
    Q --> R[Notify Operator]
    P --> S[Release Lock]
    R --> S
    T[Workflow Error Trigger] --> U[Release Failed Execution Lock]
    U --> V[Notify Operator]
```
