# Security Architecture Design

## 1. Architecture Objective

The objective of this architecture is to design an AI-powered defense system that detects, contains, and responds to phishing-based account takeover across an enterprise environment.

The system connects email security, identity monitoring, user behavior analytics, threat intelligence, AI-driven risk scoring, SOC automation, and human analyst oversight into a single coherent defense workflow — reducing the time from initial phishing delivery to incident containment.

---

## 2. Threat Scenario

**Selected threat:** Phishing leading to account takeover

An attacker delivers a phishing email to an employee. The employee is tricked into submitting credentials on a fake login page. The attacker then uses those credentials to access the real account, where they may read email, download files, create forwarding rules, and launch further attacks from the compromised identity.

This threat bypasses traditional perimeter defenses because the attacker uses valid credentials. Effective defense requires layered detection across email delivery, identity authentication, and post-login behavior.

Full threat details: see `threat-scenario.md`

---

## 3. System Goals

The AI-powered defense system is designed to:

- Detect phishing emails before users interact with them
- Monitor user interaction with suspicious links and attachments
- Detect risky logins following credential exposure
- Identify abnormal post-login behavior that indicates account compromise
- Combine multi-layer signals into a unified risk score
- Automate low-risk and clearly-defined response actions
- Escalate high-confidence or high-impact incidents to human analysts
- Reduce mean time to detect (MTTD) and mean time to respond (MTTR)
- Continuously improve detection accuracy through analyst feedback

---

## 4. Architecture Components

The defense system is composed of eight integrated layers:

### Layer 1 — Email Security

Analyzes all inbound email for phishing indicators before delivery. Evaluates sender reputation, message content, link destinations, attachment types, domain authentication results, and lookalike domain patterns.

**Function:** First line of defense. Blocks or quarantines clearly malicious emails; flags ambiguous ones for review.

### Layer 2 — Identity and Access Monitoring

Monitors authentication events from the identity provider. Captures login location, device fingerprint, IP reputation, MFA results, time of access, and session behavior.

**Function:** Detects suspicious logins that follow potential credential exposure.

### Layer 3 — User Behavior Analytics (UBA)

Establishes a behavioral baseline for each user. Detects deviations such as unusual file downloads, access to applications the user has never used, creation of email forwarding rules, and mass email sending.

**Function:** Identifies post-compromise activity that indicates the account is being misused.

### Layer 4 — Threat Intelligence

Enriches internal signals with external intelligence about malicious domains, IP addresses, phishing campaign infrastructure, and known attacker tooling.

**Function:** Adds context to help distinguish genuine threats from false positives.

### Layer 5 — AI Risk Scoring Engine

Aggregates signals from Layers 1–4 and produces a combined risk score for each email, session, and user. Uses weighted scoring logic that can be enhanced with machine learning over time.

**Function:** Central decision engine. Determines risk level and triggers appropriate response tier.

### Layer 6 — SOC Automation / SOAR

Executes automated, pre-approved response actions for clearly defined scenarios. Handles ticket creation, email quarantine, session revocation, MFA enforcement, analyst notification, and evidence collection.

**Function:** Reduces analyst workload on repetitive tasks and compresses response time.

### Layer 7 — Human Analyst Review

Provides analysts with enriched alert context, AI-generated summaries, timeline visualizations, and recommended actions. Required for any high-impact response decision.

**Function:** Ensures human judgment governs the most sensitive response actions.

### Layer 8 — Incident Reporting and Feedback Loop

Documents the full incident lifecycle. Analyst decisions are fed back into the risk scoring engine and detection rules to improve future detection.

**Function:** Enables continuous improvement and closes the detection loop.

---

## 5. Data Sources

The defense system depends on the following data sources:

| Data Source | Layer Used | What It Provides |
|---|---|---|
| Email gateway logs | Email Security | Sender, recipients, delivery metadata |
| Email message content | Email Security | Subject, body text, HTML structure |
| URL and link data | Email Security, Threat Intel | Link destinations, redirect chains |
| Domain reputation feeds | Email Security, Threat Intel | Domain age, reputation, category |
| Identity provider logs | Identity Monitoring | Login events, MFA results, session data |
| Device and endpoint telemetry | Identity Monitoring | Device ID, OS, browser fingerprint |
| Geolocation and IP data | Identity Monitoring, Threat Intel | Login location, IP reputation |
| Cloud application access logs | UBA | Application usage, file access, permissions |
| File access and download logs | UBA | Files accessed, volume, sensitivity |
| Email forwarding and rule logs | UBA | New forwarding rules, inbox modifications |
| Threat intelligence feeds | Threat Intel | Known malicious IPs, domains, campaigns |
| SOC analyst feedback | Feedback Loop | True/false positive classifications |

These data sources allow the system to connect the complete attack chain: from initial email delivery through credential theft, suspicious login, account misuse, and containment.

---

## 6. AI Integration Points

AI is integrated at ten points across the architecture. Full details in `ai-integration-plan.md`.

| # | Integration Point | Layer |
|---|---|---|
| 1 | Email content analysis | Email Security |
| 2 | Link and domain analysis | Email Security |
| 3 | Sender behavior analysis | Email Security |
| 4 | Login anomaly detection | Identity Monitoring |
| 5 | Impossible travel detection | Identity Monitoring |
| 6 | Post-login behavior analytics | UBA |
| 7 | Threat intelligence enrichment | Threat Intel |
| 8 | Combined risk scoring | Risk Engine |
| 9 | Incident summarization and timeline | Analyst Support |
| 10 | Continuous model improvement | Feedback Loop |

---

## 7. Detection Workflow

Detection follows a layered sequence:

1. **Email arrives** — email gateway captures and routes to analysis
2. **AI email analysis** — content, links, sender, and domain evaluated; risk score assigned
3. **High-risk email** — quarantined automatically; analyst notified for critical cases
4. **User interaction monitoring** — if delivered, system monitors whether user clicks links or opens attachments
5. **Login monitoring** — identity provider signals evaluated post-credential exposure
6. **AI login anomaly detection** — suspicious location, device, timing, or MFA patterns flagged
7. **Post-login UBA** — file access, application usage, and email activity monitored for deviations
8. **Threat intelligence enrichment** — IPs, domains, and sessions cross-referenced against threat feeds
9. **Combined risk score** — all signals aggregated; risk level and action tier determined

Full workflow details: see `detection-response-workflow.md`

---

## 8. Response Workflow

Response actions are tiered by risk level and impact:

| Risk Level | Automated Actions | Human-Approved Actions |
|---|---|---|
| Low | Continue monitoring, log event | None required |
| Medium | Flag session, notify user, open ticket | Analyst reviews within SLA |
| High | Require MFA re-auth, flag account, escalate | Analyst validates and approves next steps |
| Critical | Revoke session, require password reset, isolate account | Analyst leads full incident response |

Key response principles:
- **Automation handles speed** — repetitive, low-risk actions are automated to compress MTTR
- **Humans handle judgment** — irreversible or high-impact actions require analyst approval
- **Evidence travels with alerts** — every alert includes supporting evidence so analysts don't start from scratch

---

## 9. Human Oversight

Human oversight governs the most sensitive decisions in the response workflow.

**Actions that can be automated without approval:**

- Enriching alerts with threat intelligence
- Assigning risk scores and tiers
- Opening incident tickets
- Quarantining clearly malicious emails
- Searching for and removing similar phishing emails
- Sending MFA re-authentication challenges
- Notifying the analyst on-call
- Logging all events for audit purposes

**Actions requiring explicit human approval:**

- Disabling or locking a user account
- Revoking all active sessions for a user
- Isolating a device or endpoint from the network
- Deleting files or emails
- Modifying production security configurations
- Escalating to legal, compliance, or HR teams
- Communicating with affected customers or external parties
- Reporting to regulators

Human oversight ensures that AI accelerates detection and response without creating unsafe or disruptive outcomes. The analyst remains in command of all decisions with irreversible consequences.

---

## 10. Risks and Failure Points

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| False positives disrupting legitimate users | Medium | Medium | Tiered scoring; route medium risk to review not quarantine |
| False negatives missing real phishing | Medium | High | Combine email + identity + behavior signals; post-delivery monitoring |
| AI incorrect recommendations | Low | High | Require analyst validation; provide supporting evidence with every recommendation |
| Over-automation causing account lockouts | Low | High | Automate only clearly defined low-risk actions; require approval for account changes |
| Compromised trusted account bypassing detection | Medium | Critical | Behavioral baselining; post-login UBA catches deviations even from trusted accounts |
| Poor data quality weakening detection | Medium | High | Monitor data pipeline health; validate log completeness continuously |
| Prompt injection or AI manipulation | Low | High | Treat external content as untrusted; separate instructions from retrieved data |
| Privacy and governance concerns from UBA | Low | Medium | Role-based access; audit logs; clear acceptable use policy |

Full analysis: see `risk-and-failure-analysis.md`

---

## 11. Governance and Monitoring

The AI-powered defense system must be actively governed and continuously monitored.

**Governance requirements:**

- Written policy defining the scope and limits of AI-assisted security monitoring
- Role-based access control for security systems and alert queues
- Complete audit log of all AI recommendations and automated actions taken
- Human approval gates for sensitive response actions
- Regular red team testing of detection coverage
- Quarterly review of false positive and false negative rates
- Privacy controls for user behavior monitoring data
- Documented AI limitations shared with security leadership
- Regular analyst training on working with AI-generated recommendations

**Operational metrics to track:**

| Metric | Purpose |
|---|---|
| Alert volume | Identify detection gaps or rule noise |
| True positive rate | Measure detection accuracy |
| False positive rate | Measure analyst overload risk |
| False negative rate | Measure missed threat risk |
| Mean time to detect (MTTD) | Measure detection speed |
| Mean time to respond (MTTR) | Measure response efficiency |
| Automated actions per week | Track automation coverage |
| Analyst override rate | Identify AI recommendation quality issues |
| Model performance drift | Catch degrading detection accuracy over time |

---

## 12. Conclusion

This architecture demonstrates how AI can be integrated across all phases of a security defense program — from email delivery through account compromise detection, response automation, and continuous improvement — without removing human judgment from the decisions that matter most.

The design is layered, so each component adds detection coverage the previous one cannot provide alone. Email security alone cannot detect a login from a new country. Login monitoring alone cannot detect a forwarding rule created after access. User behavior analytics alone cannot detect a newly registered phishing domain. Only by connecting all layers through a unified risk scoring engine can the system detect the full attack chain reliably.

AI improves speed, scale, and consistency. Human oversight ensures accountability, accuracy on complex cases, and safe governance of high-impact decisions. Together, they form a defense system that is both effective and trustworthy.
