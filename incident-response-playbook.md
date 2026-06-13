# Incident Response Playbook

## Playbook Name

**Phishing-Based Account Takeover Response Playbook**

## Version

1.0

## Scope

This playbook covers the detection, investigation, containment, and remediation of phishing attacks that have resulted in — or are suspected of resulting in — account takeover. It applies to all employee accounts across email, cloud applications, and identity platforms.

---

## Trigger Conditions

This playbook is activated when any of the following conditions are met:

| Trigger | Source System |
|---|---|
| Combined session risk score ≥ 100 (Critical) | Risk Scoring Engine |
| Impossible travel detected within a single session | Identity Monitoring |
| Login from new country after phishing email flagged | Email Security + Identity |
| User clicked a suspicious link and new session opened | User Interaction Monitoring |
| New email forwarding rule to external address created | UBA |
| Large file download from cloud storage following anomalous login | UBA |
| Multiple failed MFA attempts from unfamiliar device | Identity Monitoring |
| User or colleague reports suspicious account behavior | Manual Report |

---

## Severity Classification

Before beginning the response steps, classify the incident severity.

| Severity | Criteria |
|---|---|
| P1 — Critical | Executive or admin account; sensitive data accessed; financial fraud suspected; multiple users affected |
| P2 — High | Standard employee account; suspicious login confirmed; files or emails accessed |
| P3 — Medium | Phishing email clicked; no confirmed login; monitoring elevated |
| P4 — Low | Phishing email delivered; no user interaction confirmed |

---

## Response Steps

### Step 1: Validate the Alert

**Owner:** SOC Analyst (Tier 1)
**Time target:** Within 15 minutes of alert

Actions:
- [ ] Review the phishing email: sender, subject, links, attachments, authentication results
- [ ] Confirm whether the email was delivered, quarantined, or already removed
- [ ] Confirm whether the user interacted with any suspicious link or attachment
- [ ] Check the risk score and which signals triggered it
- [ ] Determine if the alert is a true positive or a likely false positive

**Decision point:**
- If false positive → document, close alert, no further action
- If true positive or uncertain → proceed to Step 2

---

### Step 2: Review Login Activity

**Owner:** SOC Analyst (Tier 1 or 2)
**Time target:** Within 30 minutes of alert

Actions:
- [ ] Pull all login events for the affected user for the past 24–72 hours
- [ ] Check login locations, IP addresses, and device fingerprints
- [ ] Identify any logins from new countries, new devices, or unusual times
- [ ] Check MFA event logs — was MFA challenged? Did it pass or fail?
- [ ] Identify any impossible travel events
- [ ] Check if the same IP or device has attempted to access other accounts

**Decision point:**
- No suspicious login → continue monitoring, close at P4
- Suspicious login confirmed → proceed to Step 3

---

### Step 3: Revoke Suspicious Sessions

**Owner:** SOC Analyst (Tier 2) — **requires supervisor confirmation for P1 incidents**
**Time target:** Within 45 minutes of alert

Actions:
- [ ] Identify all active sessions for the affected account
- [ ] Revoke any sessions that match the suspicious login profile (location, device, IP)
- [ ] If account compromise is confirmed or highly probable, revoke all active sessions
- [ ] Document which sessions were revoked and at what time

> **Note:** Session revocation will sign the user out of all applications immediately. Notify the user before or immediately after taking this action.

---

### Step 4: Require Password Reset

**Owner:** SOC Analyst (Tier 2)
**Time target:** Within 45 minutes of alert

Actions:
- [ ] Trigger a forced password reset for the affected account
- [ ] Ensure the user is notified immediately with clear instructions
- [ ] Confirm the reset completes successfully before marking this step done
- [ ] If the user cannot be reached, contact their manager or HR

---

### Step 5: Require MFA Verification

**Owner:** SOC Analyst (Tier 2)
**Time target:** Concurrent with Step 4

Actions:
- [ ] Require MFA re-enrollment or re-verification for the affected account
- [ ] Check whether any rogue MFA devices were enrolled during the suspicious session
- [ ] If rogue devices found, remove them and force fresh enrollment from a trusted device
- [ ] Confirm MFA is configured on all relevant services for this account

---

### Step 6: Review Account Activity for Impact Assessment

**Owner:** SOC Analyst (Tier 2) or Incident Responder
**Time target:** Within 2 hours of alert

Actions:
- [ ] Review all file access events during the suspicious session window
- [ ] Identify files accessed, downloaded, or shared externally
- [ ] Review email activity: messages read, sent, deleted, or forwarded
- [ ] Check for email forwarding rules or new inbox delegates
- [ ] Review cloud application access: what applications were opened?
- [ ] Check for any permission changes or admin operations performed
- [ ] Check for any integrations or OAuth applications authorized during the session
- [ ] Assess sensitivity of any data accessed (PII, financial, legal, IP)

**Document:** List of all data accessed or potentially exfiltrated, timestamps, and sensitivity classification

---

### Step 7: Remove Phishing Emails from Other Inboxes

**Owner:** SOC Analyst (Tier 1 or 2)
**Time target:** Within 1 hour of alert

Actions:
- [ ] Search all inboxes for emails from the same sender address and domain
- [ ] Search for emails with the same subject line or similar link structure
- [ ] Quarantine or delete identified phishing emails from all user inboxes
- [ ] Check whether the compromised account sent internal phishing emails to other users
- [ ] If internal phishing occurred, identify all recipients and assess whether any interacted

---

### Step 8: Notify Affected Users

**Owner:** SOC Analyst + Communications/HR (as needed)
**Time target:** Within 2 hours of alert

Actions:
- [ ] Notify the directly affected user of the incident and what actions were taken
- [ ] Provide clear guidance on what the user should do next (new password, MFA re-enrollment)
- [ ] Notify any other users who received the same phishing email
- [ ] If internal phishing was sent from the compromised account, notify all recipients
- [ ] Keep notifications factual and calm — avoid language that creates unnecessary alarm
- [ ] For P1 incidents, loop in the affected user's manager and HR immediately

---

### Step 9: Preserve Evidence

**Owner:** SOC Analyst / Incident Responder
**Time target:** Ongoing from Step 1

Actions:
- [ ] Export and preserve the original phishing email with full headers
- [ ] Preserve login event logs for the suspicious session
- [ ] Preserve file access logs from the investigation window
- [ ] Capture screenshots of the fake login page (if still accessible via safe browsing tools)
- [ ] Document all actions taken, timestamps, and decision rationale in the incident ticket
- [ ] Do not modify or delete evidence until the incident is fully closed and reviewed

---

### Step 10: Escalation Decision

**Owner:** SOC Lead or Security Manager
**Trigger:** Any of the following conditions present

Escalate to legal, compliance, HR, or senior leadership if:

- [ ] A privileged or administrator account was compromised
- [ ] Sensitive personal data (PII, PHI) was accessed or exfiltrated
- [ ] Financial accounts, payment systems, or banking details were accessed
- [ ] Multiple employees are affected — possible coordinated campaign
- [ ] Malware was delivered through the phishing chain
- [ ] Evidence of attacker persistence (rogue accounts, enrolled devices, modified configs)
- [ ] External parties (customers, regulators) may need to be notified
- [ ] Regulatory reporting obligations may apply (GDPR, HIPAA, SOX)

---

### Step 11: Document the Incident

**Owner:** Incident Responder / SOC Lead
**Time target:** Completed within 24 hours of containment

Incident documentation must include:

- [ ] Incident summary: what happened, when, how
- [ ] Full attack timeline with timestamps
- [ ] Affected users and accounts
- [ ] Data accessed or potentially exfiltrated
- [ ] All response actions taken and by whom
- [ ] Whether containment was successful
- [ ] Outstanding risk items and open questions
- [ ] Regulatory or legal considerations

---

### Step 12: Post-Incident Review and Improvement

**Owner:** SOC Lead + Security Architecture team
**Time target:** Within 5 business days of incident closure

Actions:
- [ ] Conduct a post-incident review with the responding team
- [ ] Identify what worked well and what did not
- [ ] Identify whether any detection rules should be updated
- [ ] Identify whether any playbook steps should be revised
- [ ] Update AI scoring weights or detection thresholds based on lessons learned
- [ ] Update user security awareness training if the attack exploited a common user behavior
- [ ] Share sanitized findings with the broader team for learning

---

## Escalation Contacts

| Role | When to Contact |
|---|---|
| SOC Tier 2 Analyst | Any confirmed compromise |
| SOC Lead | P1 or P2 incidents, escalation decisions |
| Security Manager | P1 incidents, legal/regulatory triggers |
| Legal Counsel | Suspected data breach, regulatory reporting |
| HR | Insider threat component, employee communications |
| IT Admin | Account changes, device isolation, infrastructure impact |
| Communications | External communications, customer notification |

---

## Playbook Maintenance

This playbook should be reviewed and updated:

- After every P1 or P2 incident
- When new attack patterns are observed
- When the underlying detection or response tooling changes
- At minimum, quarterly
