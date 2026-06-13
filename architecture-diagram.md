# Architecture Diagram

## Overview

This document contains three architecture representations:

1. Simple text flow — the high-level system overview
2. Detailed component flow — layer-by-layer data movement
3. Mermaid diagram — rendered automatically on GitHub

---

## 1. Simple Architecture Flow

```
┌─────────────────────────────────────────┐
│           INBOUND EMAIL                 │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│         EMAIL SECURITY LAYER            │
│  Sender · Content · Links · Attachments │
│  SPF / DKIM / DMARC · Domain Reputation │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│        AI PHISHING RISK SCORE           │
│  Low → Deliver  ·  High → Quarantine    │
└──────────────────┬──────────────────────┘
                   │
          (if delivered)
                   │
                   ▼
┌─────────────────────────────────────────┐
│      USER INTERACTION MONITORING        │
│  Link click · Credential submission     │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│     IDENTITY & LOGIN MONITORING         │
│  Location · Device · MFA · IP · Time    │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│      USER BEHAVIOR ANALYTICS            │
│  Files · Apps · Forwarding · Downloads  │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│    THREAT INTELLIGENCE ENRICHMENT       │
│  IOC matching · Domain age · Feed data  │
└──────────────────┬──────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│      COMBINED RISK SCORING ENGINE       │
│  All layer scores → Final risk tier     │
└──────────────────┬──────────────────────┘
                   │
         ┌─────────┴─────────┐
         │                   │
         ▼                   ▼
┌────────────────┐   ┌───────────────────┐
│ SOC AUTOMATION │   │  HUMAN ANALYST    │
│  Low/Med Risk  │   │  High/Crit Risk   │
└────────┬───────┘   └────────┬──────────┘
         │                    │
         └─────────┬──────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│    INCIDENT REPORT + FEEDBACK LOOP      │
│  Improve detection · Tune scoring       │
└─────────────────────────────────────────┘
```

---

## 2. Detailed Data Flow

```
[Email Gateway]
    │  Sender address, display name, subject,
    │  body, links, attachments, auth results
    ▼
[AI Email Analysis Engine]
    │  Content NLP · Link classifier
    │  Sender history check · Domain age
    │  SPF/DKIM/DMARC validation
    ▼
[Phishing Risk Score]
    ├── 0–29   → Deliver to inbox
    ├── 30–59  → Deliver + warning banner + flag
    ├── 60–100 → Quarantine
    └── 100+   → Quarantine + analyst escalation
         │
         │ (if delivered)
         ▼
[User Interaction Monitor]
    │  Link click events · Credential form submissions
    │  Attachment opens · Phishing report submissions
    ▼
[Identity Provider Logs]
    │  Login country/city · Device fingerprint
    │  Login time · IP address · MFA result
    ▼
[AI Login Anomaly Detector]
    │  Baseline comparison · Impossible travel
    │  New device flag · Risky IP check
    ▼
[User Behavior Analytics Engine]
    │  File access patterns · App access deviation
    │  Forwarding rule creation · Bulk email send
    │  Sensitive data access · Admin operations
    ▼
[Threat Intelligence Enrichment]
    │  Domain blocklist match · IP reputation
    │  PhishTank / VirusTotal / IOC feeds
    │  Domain registration age
    ▼
[Combined Risk Scoring Engine]
    │  Weighted aggregation of all sub-scores
    │  Final risk tier assignment
    │  Response recommendation generated
    ▼
    ├── Low Risk  → Monitoring continues
    ├── Medium    → Flag + review queue
    ├── High      → MFA challenge + SOC notification
    └── Critical  → SOAR playbook triggered
         │
         ▼
[SOAR Automation Layer]
    │  Open incident ticket · Quarantine email
    │  Send MFA challenge · Collect evidence
    │  Notify analyst on-call
    ▼
[Human Analyst Review]
    │  AI-generated summary · Evidence review
    │  Validate signals · Approve response
    │  Revoke session · Reset password
    │  Account investigation
    ▼
[Incident Report]
    │  Timeline · Affected assets · Impact
    │  Actions taken · Lessons learned
    ▼
[Feedback Loop]
    └── Update scoring weights
        Update detection rules
        Retrain behavioral baselines
        Improve playbooks
```

---

## 3. Mermaid Diagram

```mermaid
flowchart TD
    A[📧 Inbound Email] --> B[Email Security Layer]
    B --> C[AI Email Analysis]
    C --> D[Phishing Risk Score]

    D --> |0–29 Low| E[✅ Deliver to Inbox]
    D --> |30–59 Medium| F[⚠️ Deliver + Warning Banner]
    D --> |60–100 High| G[🚫 Quarantine Email]
    D --> |100+ Critical| H[🚨 Quarantine + Escalate]

    E --> I[User Interaction Monitoring]
    F --> I

    I --> |User clicked link| J[Identity & Login Monitoring]

    J --> K[AI Login Anomaly Detection]
    K --> L[User Behavior Analytics]
    L --> M[Threat Intelligence Enrichment]
    M --> N[Combined Risk Scoring Engine]

    N --> |0–39 Low| O[🟢 Continue Monitoring]
    N --> |40–69 Medium| P[🟡 Flag Session for Review]
    N --> |70–99 High| Q[🔴 MFA Challenge + SOC Alert]
    N --> |100+ Critical| R[🚨 SOAR Automation Triggered]

    R --> S[Automated Actions]
    S --> S1[Open Incident Ticket]
    S --> S2[Revoke Suspicious Session]
    S --> S3[Force Password Reset]
    S --> S4[Notify Analyst]

    Q --> T[Human Analyst Review]
    R --> T

    T --> U{Confirmed Compromise?}
    U --> |Yes| V[Full Incident Response Playbook]
    U --> |No - False Positive| W[Close Alert + Tune Detection]

    V --> X[Incident Report]
    W --> X
    X --> Y[Feedback Loop]
    Y --> |Update weights + rules| C
```

---

## 4. Layer Summary Reference

| Layer | Purpose | Key Technology |
|---|---|---|
| Email Security | Detect phishing before delivery | Email gateway, NLP classifier, domain reputation |
| Identity Monitoring | Detect suspicious logins | Identity provider, MFA logs, geolocation |
| User Behavior Analytics | Detect post-compromise misuse | UEBA engine, activity logs, baseline models |
| Threat Intelligence | Add external context to signals | Threat feeds, IOC databases, domain intelligence |
| Risk Scoring Engine | Aggregate all signals into a decision | Weighted scoring model / ML classifier |
| SOC Automation | Execute fast, pre-approved responses | SOAR platform, ticketing system |
| Human Analyst Review | Govern high-impact decisions | SIEM dashboard, analyst workbench |
| Feedback Loop | Improve detection over time | Labeled data pipeline, model retraining |
