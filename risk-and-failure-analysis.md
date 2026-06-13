# Risk and Failure Analysis

## Purpose

This document identifies the risks, limitations, and potential failure points in the AI-powered defense system. For each risk, it defines the likelihood, potential impact, and the mitigation strategies that should be in place.

A security system that does not account for its own failure modes is not a complete design. Understanding where the system can fail is as important as understanding where it succeeds.

---

## Risk 1: False Positives — Legitimate Activity Flagged as Suspicious

**Description:**
The system incorrectly classifies a legitimate email or login as suspicious, triggering unnecessary alerts, quarantines, or account actions against non-malicious users.

**Examples:**
- A new vendor's first email is quarantined because they have no prior relationship with the organization
- A legitimate IT password reset email is flagged due to urgent language
- An employee traveling internationally triggers an impossible travel alert from their home country the same morning
- A legitimate bulk email from HR triggers the mass-send behavioral anomaly

**Likelihood:** Medium

**Impact:** Medium — analyst time wasted, legitimate users disrupted, erosion of trust in the system

**Mitigations:**
- Use tiered risk scoring rather than binary block/allow decisions — ambiguous cases go to review, not quarantine
- Build and maintain an allowlist of verified trusted senders and known vendor domains
- Apply contextual weighting (e.g., MFA passed + known device reduces login risk even from new location)
- Route medium-risk alerts to analyst review instead of automated action
- Track false positive rate by rule and tune thresholds based on analyst feedback
- Allow users to report false positives for rapid remediation

---

## Risk 2: False Negatives — Real Attacks Missed

**Description:**
The system fails to detect a genuine phishing attack or account compromise, allowing the attacker to operate undetected.

**Examples:**
- A phishing email arrives from a freshly registered domain with no reputation history — scoring below the quarantine threshold
- A compromised trusted account sends internal phishing with no suspicious sending domain
- An attacker with a stolen session moves very slowly and carefully, staying within normal behavioral patterns
- A credential relay attack bypasses MFA, leaving no failed MFA signal in the logs
- A spearphishing email contains no links or attachments — just a carefully worded payment or data request

**Likelihood:** Medium

**Impact:** High — account takeover, data theft, financial fraud, lateral movement

**Mitigations:**
- Combine signals across all layers — no single signal should be the only detection mechanism
- Add domain registration age as a signal — newly registered domains are inherently higher risk
- Monitor for behavioral deviations post-login, not just at authentication
- Use post-delivery URL rewriting to catch clicks on links that were clean at delivery but later become malicious
- Enable user-submitted phishing reports as a high-value retrospective signal
- Conduct regular threat simulation exercises to test detection coverage against new attack patterns
- Implement post-incident false negative reviews to improve future detection

---

## Risk 3: AI Incorrect Recommendations

**Description:**
An AI component — particularly the LLM incident summarization module — produces an incorrect, misleading, or hallucinated output that guides an analyst toward a wrong decision.

**Examples:**
- The incident summary incorrectly states that a user downloaded 5 GB of files when the actual volume was 50 MB
- The LLM recommends disabling an account based on signals that, on closer inspection, were all false positives
- The risk scoring engine assigns excessive weight to a single weak signal, inflating the score to critical without sufficient evidence

**Likelihood:** Low

**Impact:** High — wrong containment actions, delayed real response, loss of analyst trust in AI tools

**Mitigations:**
- Label all AI-generated content clearly as AI-generated — never present it as verified fact
- Always provide raw evidence alongside AI summaries so analysts can verify independently
- Train analysts to challenge AI recommendations, not accept them passively
- Implement structured playbooks that prevent AI from directly triggering high-impact actions
- Include confidence scores with AI recommendations — low confidence should flag for additional review
- Monitor for systematic AI errors and retrain or recalibrate affected components

---

## Risk 4: Over-Automation and Business Disruption

**Description:**
The SOAR automation layer takes too many aggressive actions based on AI risk scores, disrupting legitimate business operations through account lockouts, email blocks, or service interruptions.

**Examples:**
- An executive traveling internationally has their account automatically revoked during a critical meeting
- A batch of vendor emails is quarantined during a time-sensitive procurement process
- MFA re-authentication loops prevent users from completing urgent work

**Likelihood:** Low (with proper design)

**Impact:** High — operational disruption, executive escalations, reduced confidence in security team

**Mitigations:**
- Automate only clearly scoped, reversible, low-risk actions without approval
- Require explicit analyst approval before any action that disables account access
- Build escalation paths so high-profile users (executives, on-call engineers) trigger fast human review rather than immediate automated action
- Implement a "break glass" procedure so analysts can rapidly reverse automated actions
- Log every automated action with the risk score and signals that triggered it — full traceability

---

## Risk 5: Compromised Trusted Account Bypassing Detection

**Description:**
An attacker gains access through a trusted, previously established account — bypassing sender reputation checks, relationship history scoring, and login anomaly detection because the account has a clean baseline.

**Examples:**
- An attacker compromises a vendor's email account and sends a phishing email that passes all sender reputation checks
- An insider threat uses their own legitimate credentials to perform malicious actions that are within their normal access patterns
- An attacker gains access to an account in a country where the user has previously traveled

**Likelihood:** Medium

**Impact:** Critical — this is the hardest category of attack to detect at the email or login layer

**Mitigations:**
- Post-login behavioral analytics is the primary defense here — deviations in what the user does after login catch this category even when login checks pass
- Monitor for unusual data access volume, not just access type
- Track sensitive document access and alert on unusual combinations (e.g., someone who normally works in finance accessing HR records)
- Implement peer-group behavior analytics — flag if a user's activity diverges from their cohort
- Require additional authentication for high-sensitivity operations regardless of session state (step-up authentication)
- Threat hunting exercises can proactively look for slow-moving compromises beneath detection thresholds

---

## Risk 6: Poor Data Quality and Coverage Gaps

**Description:**
Detection quality depends entirely on the completeness and reliability of the data sources feeding the system. If critical logs are missing, delayed, or malformed, detection coverage degrades without any visible indication.

**Examples:**
- Cloud application access logs are not being collected, so post-login file access is invisible to the UBA layer
- Identity provider logs have a 30-minute delay, meaning login anomalies are not detected in real time
- Email gateway logs are missing attachment metadata, preventing attachment risk scoring
- Threat intelligence feeds expire and are not renewed, leaving the enrichment layer stale

**Likelihood:** Medium

**Impact:** High — creates invisible detection blind spots

**Mitigations:**
- Build a data health monitoring dashboard that tracks log ingestion completeness and latency
- Define minimum data source requirements for each detection layer and alert if they are not met
- Implement synthetic canary events that test detection coverage end-to-end on a scheduled basis
- Maintain an up-to-date data source registry documenting each source, owner, expected volume, and last health check
- Treat data pipeline failures as security incidents, not just operational issues

---

## Risk 7: Prompt Injection and AI System Manipulation

**Description:**
An attacker embeds instructions within a phishing email, document, or data source specifically designed to manipulate the AI components in the security system — causing them to produce incorrect outputs or bypass controls.

**Examples:**
- A phishing email body contains hidden text instructing the LLM summarization module to classify the email as safe
- A malicious document analyzed by the system contains embedded instructions that alter the AI's output
- An attacker learns the scoring thresholds and crafts emails that stay just below detection limits

**Likelihood:** Low (currently)

**Impact:** High — could cause the system to miss or misclassify real threats

**Mitigations:**
- Treat all external email content as untrusted data — never allow it to influence system instructions
- Architect AI components so that retrieved or analyzed content is clearly separated from system prompts and instructions
- Implement output validation to detect anomalous or out-of-range AI outputs before they reach analysts
- Monitor for threshold gaming — if phishing emails consistently score just below the quarantine threshold, investigate whether the scoring model has been learned
- Regularly red team the AI components specifically for prompt injection vulnerabilities

---

## Risk 8: Privacy and Governance Concerns

**Description:**
User behavior monitoring collects extensive data about employee activity. This creates potential privacy, legal, and ethical concerns if not properly governed.

**Examples:**
- UBA data is accessed by managers for performance monitoring rather than security purposes
- Employee behavior data is retained beyond necessary operational periods
- Monitoring policies are not communicated to employees, creating legal liability

**Likelihood:** Low (with proper governance)

**Impact:** Medium — legal liability, employee relations, regulatory compliance issues

**Mitigations:**
- Define and publish a clear acceptable use monitoring policy that employees acknowledge
- Restrict access to behavioral monitoring data to authorized security personnel only, using role-based access control
- Implement data retention limits — behavioral data beyond the defined window is automatically deleted
- Maintain a complete audit log of who accesses monitoring data and why
- Engage legal and HR teams in the design of the monitoring scope
- Conduct periodic privacy impact assessments as data collection scope changes

---

## Risk Summary

| Risk | Likelihood | Impact | Primary Mitigation |
|---|---|---|---|
| False positives | Medium | Medium | Tiered scoring, allowlists, analyst review for medium |
| False negatives | Medium | High | Multi-layer signals, post-delivery monitoring, UBA |
| AI incorrect recommendations | Low | High | Evidence alongside AI output, analyst validation mandatory |
| Over-automation | Low | High | Automate only reversible actions, approve account changes |
| Compromised trusted account | Medium | Critical | Post-login UBA, step-up authentication, threat hunting |
| Poor data quality | Medium | High | Data health monitoring, canary events, pipeline alerts |
| Prompt injection | Low | High | Untrusted input isolation, output validation, red teaming |
| Privacy and governance | Low | Medium | Clear policy, RBAC, retention limits, privacy impact assessment |

---

## Overall Risk Posture

The defense system significantly reduces risk compared to no AI-assisted detection. However, no system eliminates risk entirely. The most critical residual risk is the compromised trusted account scenario, where the attacker's activity looks legitimate at the email and login layers. This is why the post-login User Behavior Analytics layer is essential — it is the last reliable detection opportunity before the attacker achieves their objectives.

Human oversight, continuous data quality monitoring, and regular red team exercises are the foundational risk controls that keep all other risks within acceptable bounds.
