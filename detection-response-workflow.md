# Detection and Response Workflow

## Workflow Overview

This document describes how the AI-powered defense system moves from initial email delivery to incident containment. The workflow covers ten sequential steps spanning email detection, user monitoring, identity analysis, behavioral analysis, risk scoring, automated response, and human review.

Each step is designed to catch what the previous step could not — creating a layered detection chain that covers the full attack path from phishing delivery to account misuse.

---

## Step 1: Email Received

An inbound email arrives at the organization's email gateway.

The system collects the following input data:

| Field | Purpose |
|---|---|
| Sender email address | Check domain reputation and authentication |
| Sender display name | Detect impersonation mismatches |
| Subject line | Identify urgency and lure patterns |
| Message body | Analyze content for social engineering signals |
| Embedded links (URLs) | Extract and analyze link destinations |
| Attachment names and types | Identify dangerous file types |
| SPF / DKIM / DMARC results | Verify sender authorization and message integrity |
| Sending IP address | Check against threat intelligence |

---

## Step 2: AI Email Analysis

The AI email analysis engine evaluates each collected field for phishing indicators.

**Detection signals evaluated:**

- Unknown or first-contact sender
- Sender display name does not match sending domain
- Subject contains urgency, fear, or reward language
- Message body contains credential or payment requests
- Message uses authority impersonation (IT, Microsoft, bank)
- Embedded link points to external or suspicious URL
- Link domain is a known lookalike or typosquat
- Link domain has a poor or unknown reputation
- Attachment file type is dangerous (`.exe`, `.js`, `.xlsm`, `.docm`)
- Email authentication (SPF / DKIM / DMARC) fails

**Scoring example:**

| Signal | Points |
|---|---:|
| Unknown sender | 10 |
| Sender domain mismatch | 15 |
| Credential request | 20 |
| Suspicious link | 20 |
| Lookalike domain | 25 |
| Poor domain reputation | 25 |
| Failed authentication | 20 |
| No previous relationship | 10 |

---

## Step 3: Phishing Risk Score and Email Action

The AI engine assigns a phishing risk score and triggers the corresponding action.

| Score | Risk Level | Email Action |
|---:|---|---|
| 0 – 29 | 🟢 Low | Deliver to inbox |
| 30 – 59 | 🟡 Medium | Deliver with warning banner + flag for review |
| 60 – 100 | 🔴 High | Quarantine email |
| 100+ | 🚨 Critical | Quarantine + escalate to analyst immediately |

For quarantined emails, the system also searches for similar emails delivered to other users and queues them for review.

---

## Step 4: User Interaction Monitoring

For emails that were delivered (Low or Medium risk), the system monitors whether the user interacts with the content.

**Monitored interaction events:**

- User clicks a link flagged as suspicious
- User opens an attachment with a dangerous file type
- User navigates to a domain associated with credential harvesting
- User submits a form on an external page following a suspicious link click
- User reports the email as phishing (manual report)

Any of these events increases the risk score for that user and session and triggers the next monitoring layer.

---

## Step 5: Login Monitoring

When potential credential exposure is detected (user clicked suspicious link, email was high-risk), the identity monitoring layer enters heightened alert mode for that user.

**Login events collected:**

| Signal | Risk Indicator |
|---|---|
| Login from new country | High — unusual location |
| Login from unfamiliar device | Medium — new device fingerprint |
| Impossible travel | Critical — physically impossible movement |
| Login outside normal working hours | Medium — unusual time |
| Risky IP address | High — IP in threat intelligence |
| Multiple failed MFA attempts | High — credential relay or brute force |
| MFA device mismatch | Critical — possible MFA bypass |
| Login to multiple services in rapid sequence | Medium — credential testing |

---

## Step 6: AI Login Anomaly Detection

The AI login anomaly detection engine compares new login events against the user's historical baseline.

**Example baseline factors:**

- Countries and cities where the user normally logs in
- Devices and browsers the user normally uses
- Typical login times and days
- Applications the user normally accesses at login

A login that deviates significantly from these baselines produces a login anomaly score, which is added to the cumulative session risk score.

---

## Step 7: Post-Login User Behavior Analytics

After the session is established, the system monitors what the authenticated user does.

**Behavioral signals monitored:**

| Action | Risk Signal |
|---|---|
| Large file download (volume or sensitivity) | Account used for exfiltration |
| Access to applications never previously used | Attacker exploring the environment |
| New email forwarding rule created | Persistence mechanism |
| Bulk email sent to internal users | Lateral phishing campaign |
| Access to sensitive documents (HR, Finance, Legal) | Targeted data theft |
| Permission changes or admin actions | Privilege escalation |
| Login to cloud storage or code repository | IP or secrets theft |

Deviations from the user's normal activity pattern trigger behavioral anomaly signals, which are added to the session risk score.

---

## Step 8: Threat Intelligence Enrichment

All signals collected in Steps 1–7 are enriched with external threat intelligence before the final risk score is calculated.

**Enrichment checks performed:**

- Is the sending domain on a known phishing campaign blocklist?
- Is the login IP address associated with known attacker infrastructure?
- Is the linked URL in a phishing URL database (e.g., PhishTank, VirusTotal)?
- Has this domain been registered within the past 30 days?
- Are other organizations reporting similar phishing infrastructure?

Threat intelligence enrichment helps distinguish genuinely malicious indicators from ambiguous internal signals.

---

## Step 9: Combined Risk Scoring

The risk scoring engine aggregates all signals from all layers into a single session risk score.

**Example combined scoring:**

| Signal | Points |
|---|---:|
| Phishing email delivered (medium risk) | 30 |
| User clicked suspicious link | 20 |
| Login from new country | 25 |
| Unfamiliar device | 20 |
| New email forwarding rule created | 25 |
| Large file download | 30 |

**Total: 150 points → Critical Risk**

| Total Score | Risk Level | Response Tier |
|---:|---|---|
| 0 – 39 | 🟢 Low | Continue monitoring |
| 40 – 69 | 🟡 Medium | Flag session, monitor closely |
| 70 – 99 | 🔴 High | Require MFA, escalate to SOC |
| 100+ | 🚨 Critical | Revoke session, incident response initiated |

---

## Step 10: Response Actions

Based on the final risk score, the SOC automation layer executes the appropriate response actions.

**Automated response actions (no approval required):**

- Quarantine phishing email and remove from all inboxes
- Open an incident ticket with full signal timeline
- Send MFA re-authentication challenge to the user
- Notify the on-call SOC analyst with alert summary
- Flag the user account for heightened monitoring
- Collect session evidence for investigation

**Human-approved response actions:**

- Revoke all active sessions for the user
- Force password reset
- Disable or temporarily lock the account
- Remove suspicious email forwarding rules
- Isolate a compromised device from the network
- Begin full incident response playbook

---

## Step 11: Human Analyst Review

A human analyst reviews the enriched alert and makes the final determination.

**Analyst review checklist:**

- [ ] Was the email genuinely phishing?
- [ ] Did the user interact with it?
- [ ] Was the login legitimately the user or an attacker?
- [ ] Were any files or emails accessed that should not have been?
- [ ] Were any persistence mechanisms created (forwarding rules, enrolled devices)?
- [ ] Was the automated response sufficient, or are additional actions needed?
- [ ] Should this incident be escalated to legal, HR, or compliance teams?
- [ ] Does this appear to be part of a wider campaign?

---

## Step 12: Feedback Loop and Improvement

After the analyst closes the investigation, the outcome is fed back into the system.

**Feedback used to improve:**

- Detection rules updated based on new phishing patterns observed
- Risk scoring weights tuned based on false positive / false negative rates
- Behavioral baselines updated with confirmed legitimate activity
- New indicators of compromise added to threat intelligence feeds
- Playbook steps updated based on what worked in the response
- Analyst notes captured for team training
