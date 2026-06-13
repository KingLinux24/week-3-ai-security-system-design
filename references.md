# References

## Course Materials

- AI for Cybersecurity Certification — Week 3 Lab Instructions
- AI for Cybersecurity Certification — Week 1 Threat Landscape Analysis
- AI for Cybersecurity Certification — Week 2 Threat Detection Prototype

---

## Threat Frameworks

- **MITRE ATT&CK Framework** — Techniques referenced:
  - T1566.002 Phishing: Spearphishing Link
  - T1598 Phishing for Information
  - T1539 Steal Web Session Cookie
  - T1098 Account Manipulation
  - T1114 Email Collection
  - T1567 Exfiltration Over Web Service
  - T1534 Internal Spearphishing
  https://attack.mitre.org

- **MITRE D3FEND** — Defensive techniques reference
  https://d3fend.mitre.org

---

## Security Standards and Frameworks

- **NIST Cybersecurity Framework (CSF) 2.0**
  Govern · Identify · Protect · Detect · Respond · Recover
  https://www.nist.gov/cyberframework

- **NIST SP 800-61 — Computer Security Incident Handling Guide**
  https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final

- **NIST SP 800-92 — Guide to Computer Security Log Management**
  https://csrc.nist.gov/publications/detail/sp/800-92/final

- **OWASP Security Resources**
  https://owasp.org

---

## Email Security Standards

- **RFC 7208 — Sender Policy Framework (SPF)**
  https://datatracker.ietf.org/doc/html/rfc7208

- **RFC 6376 — DomainKeys Identified Mail (DKIM)**
  https://datatracker.ietf.org/doc/html/rfc6376

- **RFC 7489 — DMARC**
  https://datatracker.ietf.org/doc/html/rfc7489

---

## Threat Intelligence and Research

- **CISA — Phishing Guidance and Resources**
  https://www.cisa.gov/topics/cybersecurity-best-practices/phishing

- **CISA — #StopRansomware Guidance (covers phishing as initial access)**
  https://www.cisa.gov/stopransomware

- **PhishTank — Open phishing URL database**
  https://phishtank.org

- **URLhaus — Malware URL database**
  https://urlhaus.abuse.ch

- **VirusTotal — File and URL reputation**
  https://www.virustotal.com

---

## Security Operations and Architecture

- **SANS Institute — SOC and Incident Response Resources**
  https://www.sans.org

- **SOAR (Security Orchestration, Automation and Response) concepts**
  General security architecture reference

- **User and Entity Behavior Analytics (UEBA) concepts**
  General security architecture reference

---

## AI in Security

- **Generative AI and LLM Security considerations**
  General reference for prompt injection mitigations and AI governance

- **NIST AI Risk Management Framework**
  https://www.nist.gov/system/files/documents/2023/01/26/AI RMF 1.0.pdf

---

## Privacy and Governance

- **GDPR — General Data Protection Regulation**
  Reference for employee monitoring data handling requirements
  https://gdpr.eu

- **ISO/IEC 27001 — Information Security Management**
  General governance and audit log requirements reference

---

## Notes

MITRE ATT&CK technique mappings in this design are based on publicly available threat intelligence for phishing-based account takeover campaigns. AI integration design is based on general security architecture principles and does not represent any specific vendor product.

All detection thresholds and scoring weights in the prototype are illustrative starting points. Production values would be derived from historical incident data and tuned through analyst feedback.
