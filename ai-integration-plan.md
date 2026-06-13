# AI Integration Plan

## Purpose

This document defines exactly where and how AI is integrated into the defense architecture, what each integration point does, what data it consumes, and what output it produces. It also distinguishes between rule-based AI (explicit logic) and learned AI (model-based), and explains the governance controls that apply to each.

---

## Summary Table

| # | Integration Point | AI Type | Input | Output |
|---|---|---|---|---|
| 1 | Email content analysis | Rule-based + NLP | Email subject, body | Phishing content score |
| 2 | Link and domain analysis | Rule-based + reputation | URLs, domain metadata | Link risk score |
| 3 | Sender behavior analysis | Rule-based + history | Sender address, history | Sender risk score |
| 4 | Login anomaly detection | Statistical / ML | Login events, baseline | Login anomaly score |
| 5 | Impossible travel detection | Rule-based | Login geolocation + time | Travel anomaly flag |
| 6 | User behavior analytics | Behavioral ML | Activity logs, baseline | Behavioral risk score |
| 7 | Threat intelligence enrichment | Lookup + ML classification | IPs, domains, URLs | Threat context |
| 8 | Combined risk scoring | Weighted aggregation | All layer scores | Final risk score + tier |
| 9 | Incident summarization | LLM / generative AI | Alert signals, timeline | Summary + recommendations |
| 10 | Continuous model improvement | Supervised learning | Analyst feedback labels | Improved model weights |

---

## Integration Point 1: Email Content Analysis

**What it does:**
Analyzes the subject line and message body for social engineering patterns — urgency, fear, authority impersonation, credential requests, and payment pressure.

**AI approach:**
Keyword-based rule engine combined with a natural language classifier that identifies intent patterns beyond simple keyword matching. For example, "Please verify your account details to avoid suspension" does not contain the word "password" but clearly signals a credential harvest attempt.

**Input data:** Subject line, message body (plain text and HTML)

**Output:** Content risk score (0–100) and list of triggered signals

**Governance:**
Content analysis is fully automated. No human approval required. Results feed into the overall phishing risk score.

---

## Integration Point 2: Link and Domain Analysis

**What it does:**
Extracts all URLs from the email body and analyzes them for suspicious characteristics.

**Checks performed:**
- Does the display text differ from the actual destination URL?
- Is the destination domain a known lookalike or typosquat?
- Was the domain registered within the past 30 days?
- Does the domain appear on known phishing blocklists?
- Does the domain use an unusual TLD or character substitution?
- Does the URL redirect through multiple intermediate domains?

**AI approach:**
Pattern matching combined with a machine learning classifier trained on known phishing and legitimate URLs. Features include domain character entropy, subdomain depth, TLD type, and redirect chain length.

**Input data:** Extracted URLs, domain metadata, reputation feeds

**Output:** Link risk score per URL, domain risk classification

---

## Integration Point 3: Sender Behavior Analysis

**What it does:**
Evaluates the sending address and domain against known communication history, authentication records, and reputation data.

**Checks performed:**
- Has this sender ever emailed this organization before?
- Does the display name match the actual sending domain?
- Does the sending domain pass SPF, DKIM, and DMARC checks?
- Is the sending IP address on a known blacklist?
- Is this domain registered recently?

**AI approach:**
Rule-based checks enhanced with historical communication graph analysis. A sender that has never appeared in the organization's email graph, combined with display name spoofing and failed authentication, creates a strong combined signal.

**Input data:** Sender address, display name, SPF/DKIM/DMARC results, email history

**Output:** Sender risk score and spoof confidence rating

---

## Integration Point 4: Login Anomaly Detection

**What it does:**
Compares each login event against the user's historical access patterns and flags statistically unusual login behavior.

**Monitored dimensions:**
- Geographic location (country, city, ISP)
- Device and browser fingerprint
- Time of day and day of week
- IP address and ASN
- Access velocity (time between logins to different services)

**AI approach:**
Statistical anomaly detection using rolling baseline models per user. A login from a country the user has never logged in from, combined with an unrecognized device, produces a high anomaly score even if the credentials are correct.

**Input data:** Identity provider login events, device telemetry, geolocation data

**Output:** Login anomaly score (0–100) and dimension-level explanation

---

## Integration Point 5: Impossible Travel Detection

**What it does:**
Detects physically impossible login patterns — for example, a user logging in from London and then from Singapore 45 minutes later.

**AI approach:**
Rule-based calculation using login geolocation and timestamp delta. Maximum realistic travel speed is used to determine whether the time between two logins from different locations is physically possible.

**Input data:** Login timestamps, geolocation coordinates

**Output:** Binary impossible travel flag + time/distance calculation

**Note:** This is one of the highest-confidence signals in the system. Impossible travel almost always indicates either account compromise or VPN/proxy use. Both scenarios warrant investigation.

---

## Integration Point 6: Post-Login User Behavior Analytics

**What it does:**
Monitors what an authenticated user does after login and detects deviations from their normal activity pattern.

**Behavioral dimensions monitored:**
- Which files and folders are accessed, and in what volume
- Which cloud applications are used
- Whether new email rules or delegates are created
- Whether bulk messages are sent
- Whether admin or privileged operations are performed
- Whether data is uploaded to external services

**AI approach:**
Unsupervised behavioral baseline model (e.g., UEBA). Each user's normal behavior is modeled over time. Activity that falls outside normal variance triggers a behavioral anomaly signal. The model is updated continuously as new legitimate activity is confirmed.

**Input data:** File access logs, application logs, email activity logs, cloud audit logs

**Output:** Behavioral anomaly score per action type, deviation summary

---

## Integration Point 7: Threat Intelligence Enrichment

**What it does:**
Cross-references all internal signals (IPs, domains, URLs, file hashes) against external threat intelligence to add context.

**Sources consulted:**
- Commercial threat intelligence feeds (e.g., Recorded Future, CrowdStrike)
- Open-source feeds (e.g., PhishTank, URLhaus, CISA Known IOCs)
- VirusTotal for URL and domain reputation
- WHOIS data for domain registration age and registrant

**AI approach:**
Automated lookup and classification. AI categorizes the returned threat context as relevant or not based on confidence scores and source reliability. Novel or uncategorized domains are flagged for analyst review rather than ignored.

**Input data:** IPs, domains, URLs, sending infrastructure

**Output:** Threat context labels (known malicious / suspicious / clean / unknown), confidence score, source attribution

---

## Integration Point 8: Combined Risk Scoring Engine

**What it does:**
Aggregates all layer-level scores into a single combined risk score for the email, session, or user. Applies weighted scoring to reflect the relative reliability of each signal.

**Aggregation logic:**
Each layer contributes a sub-score. Sub-scores are combined using a weighted sum. Weights reflect how reliably each signal correlates with actual compromise based on historical data.

**Example weights:**

| Layer | Weight |
|---|---:|
| Email content score | 0.20 |
| Link and domain score | 0.25 |
| Sender behavior score | 0.15 |
| Login anomaly score | 0.20 |
| Behavioral analytics score | 0.20 |

**AI approach:**
Initially rule-based weighted aggregation. Can evolve to a trained classification model as labeled historical data accumulates, allowing the system to learn optimal weights from analyst-confirmed outcomes.

**Input data:** All layer sub-scores + threat intelligence context

**Output:** Combined risk score (0–200+), risk tier, recommended response action, signal explanation

---

## Integration Point 9: Incident Summarization

**What it does:**
When a high-risk or critical alert is generated, AI produces a plain-language summary of what happened, a timeline of events, affected assets and users, and recommended next steps — so the analyst can act immediately rather than spending time reconstructing the incident from raw logs.

**AI approach:**
Large language model (LLM) prompted with structured alert data, timeline events, and playbook context. The model generates a concise, factual narrative summary. The summary is clearly labelled as AI-generated and must be validated by the analyst.

**Output example:**
> "At 14:32, user [redacted] received a phishing email from a newly registered domain spoofing Microsoft. The email contained a credential-harvesting link. At 15:04, a login was recorded from Nigeria — a country this user has never logged in from — on an unrecognized device. Authentication passed. Between 15:06 and 15:41, 2.3 GB of files were downloaded from the company SharePoint. A new email forwarding rule to an external address was created at 15:12. Combined risk score: 175 (Critical). Recommended actions: revoke session, force password reset, remove forwarding rule, preserve evidence, open incident."

**Governance:**
LLM summaries are clearly marked as AI-generated. Analysts are trained not to accept summaries at face value. All underlying evidence remains accessible for manual review.

---

## Integration Point 10: Continuous Improvement

**What it does:**
Collects analyst feedback on every closed alert and uses it to improve detection accuracy over time.

**Feedback types collected:**
- True positive: confirmed phishing / confirmed compromise
- False positive: legitimate activity incorrectly flagged
- True negative: correctly allowed through
- False negative: missed attack (identified post-incident)

**AI approach:**
Analyst classifications are used as training labels to retrain scoring models periodically. Weight adjustments target reduction of the most common false positive patterns without increasing false negative rates. Model changes are tested in shadow mode before deployment.

**Governance:**
All model updates require review and sign-off before deployment. Significant changes require red team validation against historical attack scenarios.

---

## AI Integration Summary

AI improves this defense system across three dimensions:

**Speed** — AI can analyze thousands of emails, logins, and behavioral events simultaneously, in real time, at a scale impossible for human analysts.

**Consistency** — AI applies the same scoring rules to every event with no fatigue, no distraction, and no inconsistency between analysts or shifts.

**Context** — AI connects signals across layers (email + login + behavior + threat intel) in ways that would require hours of manual investigation to replicate.

However, AI is not infallible. All high-impact recommendations require analyst validation. The system is designed so that AI handles volume and speed, while humans handle judgment and accountability.
