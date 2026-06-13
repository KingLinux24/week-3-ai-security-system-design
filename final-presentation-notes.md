# Final Presentation Notes

## Project Title

**AI-Powered Security Architecture for Phishing-Based Account Takeover Defense**

---

## One-Line Summary

An eight-layer, AI-powered defense architecture that detects phishing emails, identifies compromised accounts through login and behavioral analytics, and responds automatically — while keeping human analysts in control of every high-impact decision.

---

## Presentation Script (3–5 Minutes)

---

**Opening:**

This project designs an AI-powered security system for one of the most common and damaging attack scenarios in enterprise environments: phishing that leads to account takeover.

The challenge with this threat is that once an attacker has valid credentials, they look like a legitimate user. Traditional security tools that focus only on blocking malicious files or network connections miss this entirely. Effective defense requires watching the full attack chain — from the phishing email, through the login, through what the attacker does after they're inside.

---

**The Threat:**

The attack follows a predictable path. The attacker crafts a convincing phishing email. The employee clicks a link, enters their credentials on a fake login page, and the attacker logs into the real account. From there, they can read email, download files, create forwarding rules, or launch further attacks from a now-trusted internal account.

I mapped this attack chain to MITRE ATT&CK techniques to anchor the design in real attacker behavior — specifically T1566.002 for spearphishing links, T1598 for credential harvesting, T1114 for email collection, and T1098 for account manipulation through forwarding rules.

---

**The Architecture:**

The defense system is built across eight integrated layers.

The first layer is **email security** — AI analyzes the sender, message content, embedded links, attachment types, and authentication results. Each suspicious signal adds to a phishing risk score. High-risk emails are quarantined automatically. Medium-risk emails are flagged for review. This layer stops a significant portion of attacks before any user interaction.

But it can't stop everything. So the next layer monitors **user interaction** — if the email was delivered and the user clicked a suspicious link, that event feeds directly into the identity monitoring layer.

The **identity monitoring layer** watches the login that follows. Location, device, IP address, time, and MFA results are all evaluated. AI compares each login against the user's historical baseline. A login from a country this user has never logged in from, on an unrecognized device, after a high-risk email was delivered to their inbox — that combination is a very strong signal.

Even if login monitoring misses something — perhaps the attacker uses a VPN or the user has traveled before — the **user behavior analytics layer** is still watching. It monitors what happens after the login: which files are accessed, which applications are opened, whether forwarding rules are created, whether bulk data is downloaded. This layer catches the compromised-trusted-account scenario that the earlier layers cannot.

All signals from all layers are enriched with **threat intelligence** and then fed into a **combined risk scoring engine** that produces a final risk tier and recommended action.

---

**The Response:**

The response is tiered by risk level and human judgment requirements.

Low-risk events continue to be monitored. Medium-risk events are flagged for analyst review. High-risk events trigger MFA challenges and SOC escalation. Critical-risk events activate the SOAR automation layer — which opens an incident ticket, collects evidence, and notifies the analyst immediately.

And here is a key design principle: **AI handles speed, humans handle judgment.** Automated actions are limited to reversible, clearly scoped steps — opening tickets, sending MFA challenges, notifying analysts. Actions that are irreversible or high-impact — disabling accounts, revoking sessions, removing files — all require explicit analyst approval. This prevents the automation from creating more damage than the attacker.

---

**Risk and Governance:**

I also designed for failure. The most critical risk in this system is the compromised trusted account — where the attacker looks legitimate enough to pass email and login checks. The primary defense here is behavioral analytics, which catches deviations from the user's normal patterns even when the login itself looks clean.

Other risks include false positives disrupting business operations, AI producing incorrect recommendations, poor data quality creating blind spots, and prompt injection attacks attempting to manipulate the AI components. Each has a specific mitigation built into the design.

Governance requirements are documented: role-based access, audit logs, analyst approval gates, privacy controls, and quarterly model reviews.

---

**Conclusion:**

This architecture shows how AI and human judgment can work together — not in competition, but each doing what they do best.

AI brings scale, speed, and the ability to connect signals across email, identity, and behavior in real time. Human analysts bring contextual judgment, accountability, and governance of the decisions that matter most.

The result is a defense system that detects threats earlier, responds faster, and continuously improves — while remaining trustworthy and safe to operate.

---

## Key Design Decisions to Highlight

If asked to explain specific choices:

**Why tiered risk scoring rather than binary block/allow?**
Because most security decisions are not binary. Tiered scoring allows the system to act decisively on clear threats, route ambiguous cases to human review, and avoid over-blocking legitimate activity.

**Why is human approval required for account disable?**
Because disabling an account is irreversible in impact. If a legitimate executive has their account disabled during a critical negotiation due to a false positive, the security team creates a business incident on top of a security incident. Speed is important, but not at the cost of unrecoverable decisions.

**Why is post-login behavioral analytics the most important layer?**
Because it is the only layer that can catch a compromised trusted account. An attacker using valid credentials from a known location on a known device will pass every other check. Only what they do after login reveals them.

**Why does the feedback loop matter?**
Because threats evolve. A detection system built on static rules will degrade over time as attackers learn to avoid the patterns it looks for. The feedback loop is what allows the system to adapt.

---

## Files Reference

| File | What It Shows |
|---|---|
| `threat-scenario.md` | Full attack chain + MITRE ATT&CK mapping |
| `security-architecture-design.md` | Complete capstone design document |
| `detection-response-workflow.md` | 12-step detection to response workflow |
| `ai-integration-plan.md` | 10 AI integration points with technical detail |
| `risk-and-failure-analysis.md` | 8 risks with likelihood, impact, and mitigations |
| `incident-response-playbook.md` | 12-step analyst runbook with escalation logic |
| `architecture-diagram.md` | Text flow, detailed flow, and Mermaid diagram |
| `risk_scoring_prototype.py` | Working Python simulation |
