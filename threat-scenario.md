# Threat Scenario

## Selected Scenario

**Phishing leading to account takeover**

---

## Scenario Description

An attacker sends a convincing phishing email to an employee. The email contains a link to a fake login page that closely resembles a legitimate service — such as Microsoft 365, Google Workspace, or an internal company portal. The employee enters their credentials, which are silently captured by the attacker.

Using the stolen credentials, the attacker logs into the real account — potentially bypassing multi-factor authentication through real-time relay techniques (adversary-in-the-middle) or by targeting accounts where MFA is not enforced.

Once inside, the attacker has access to the employee's email, cloud storage, internal applications, and any data or permissions associated with that identity.

---

## Why This Threat Matters

Phishing-based account takeover is one of the most damaging and most common attack patterns in enterprise environments. Its danger lies in the fact that the attacker operates using **valid, legitimate credentials** — making the activity blend in with normal user behavior unless behavioral analytics and identity monitoring are in place.

Key reasons this threat is high-priority:

- No malware or exploit is required — credentials alone grant access
- Stolen sessions can bypass MFA if real-time relay techniques are used
- Attackers gain access to email, files, and connected cloud services immediately
- Compromised accounts can be used to launch secondary attacks on other employees
- Detection is harder because the attacker looks like a legitimate user
- The full impact may not be known for days or weeks after initial compromise

---

## Attacker Objectives

After gaining account access, the attacker may pursue one or more of the following goals:

- **Credential theft** — harvest stored passwords, API keys, or SSO tokens
- **Email access** — read sensitive communications, harvest contacts, find financial data
- **Data exfiltration** — download sensitive documents, intellectual property, or customer data
- **Persistence** — create hidden email forwarding rules, register backup accounts, or enroll rogue MFA devices
- **Lateral movement** — use the compromised account to phish other employees, especially finance or IT staff
- **Financial fraud** — intercept or redirect payment requests, alter bank details, approve fraudulent transactions
- **Privilege escalation** — access admin panels, cloud consoles, or HR/payroll systems

---

## Likely Targets

The attacker prioritizes high-value accounts:

| Target Role | Why They Are High-Value |
|---|---|
| Finance staff | Access to payment systems, bank accounts, financial approvals |
| Executives | Access to sensitive strategy, legal, and board communications |
| HR staff | Access to employee PII, payroll, and onboarding systems |
| IT administrators | Access to cloud consoles, identity systems, and infrastructure |
| Cloud administrators | Access to storage, compute, databases, and secrets |
| Vendor-facing employees | Trusted channel for BEC attacks against suppliers or customers |

---

## Attack Flow

The attack follows a predictable sequence:

1. **Reconnaissance** — attacker researches the target organization via LinkedIn, company website, email patterns
2. **Phishing email crafted** — attacker creates a convincing email impersonating IT, a trusted service, or a known contact
3. **Email delivered** — phishing email arrives at the target employee's inbox
4. **User clicks the link** — employee follows the link, believing it to be legitimate
5. **Fake login page captures credentials** — employee enters username and password on attacker-controlled page
6. **Optional MFA relay** — if MFA is required, attacker relays the challenge to the user in real time
7. **Attacker logs in** — attacker accesses the real account using stolen credentials
8. **Account misuse begins** — attacker reads email, accesses files, creates forwarding rules, downloads documents
9. **Lateral movement** — attacker sends phishing emails to other employees from the now-trusted compromised account
10. **Detection and response** — security system detects anomalous behavior and triggers response

---

## Attack Chain Diagram

```
Reconnaissance
      ↓
Phishing Email Created
      ↓
Email Delivered to Target
      ↓
User Clicks Link
      ↓
Credentials Captured (Fake Login Page)
      ↓
Attacker Authenticates with Real Account
      ↓
Email / Cloud / File Access
      ↓
Data Exfiltration or Forwarding Rules Created
      ↓
Lateral Movement (Internal Phishing)
      ↓
Detection and Incident Response
```

---

## MITRE ATT&CK Mapping

| Tactic | Technique | Description |
|---|---|---|
| Initial Access | T1566.002 | Phishing: Spearphishing Link |
| Credential Access | T1598 | Phishing for Information |
| Credential Access | T1539 | Steal Web Session Cookie |
| Persistence | T1098 | Account Manipulation (forwarding rules) |
| Collection | T1114 | Email Collection |
| Exfiltration | T1567 | Exfiltration Over Web Service |
| Lateral Movement | T1534 | Internal Spearphishing |

Mapping to MITRE ATT&CK allows the defense system to align detection rules and response actions with industry-standard threat intelligence.
