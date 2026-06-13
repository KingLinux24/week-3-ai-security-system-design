# Week 3 Lab — AI Security System Design

## Project Overview

This project presents a complete AI-powered security system design for the AI for Cybersecurity Certification program. It is a capstone-style design lab that brings together threat analysis (Week 1), detection prototype design (Week 2), and full security architecture (Week 3).

The design covers how an AI-powered defense system detects threats, responds to incidents, manages risk, and continuously improves — from initial phishing delivery through to post-incident review.

## Selected Threat Scenario

**Phishing leading to account takeover**

## Goal

Design a complete AI-powered defense architecture that detects suspicious emails, monitors login and session behavior, identifies post-compromise activity, triggers automated and human-approved response workflows, and improves through analyst feedback.

## Files Included

| File | Purpose |
|---|---|
| `threat-scenario.md` | Defines the threat, attack flow, and attacker objectives |
| `security-architecture-design.md` | The main capstone architecture design document |
| `detection-response-workflow.md` | Step-by-step detection and response flow |
| `ai-integration-plan.md` | Where and how AI is integrated across the system |
| `risk-and-failure-analysis.md` | Risk identification, failure points, and mitigations |
| `incident-response-playbook.md` | Analyst runbook for responding to account takeover |
| `architecture-diagram.md` | Text and Mermaid architecture diagrams |
| `final-presentation-notes.md` | Short presentation script and summary |
| `references.md` | Frameworks, standards, and course references |
| `risk_scoring_prototype.py` | Optional Python risk scoring simulation |

## Final Outcome

A complete Security Architecture Design demonstrating how AI can be integrated across detection, triage, investigation, response, and continuous improvement — while maintaining human oversight for high-impact decisions.

## How to Run the Python Prototype (Optional)

```bash
python risk_scoring_prototype.py
```

Expected output:

```
Risk Score: 145
Risk Level: Critical Risk
Action   : Revoke session · reset password · open incident ticket · notify analyst
```

No dependencies required — runs with standard Python 3.

## Architecture at a Glance

```
Phishing Email
      ↓
AI Email Analysis → Risk Score
      ↓
User Interaction Monitoring
      ↓
Identity & Login Monitoring → Login Risk Score
      ↓
User Behavior Analytics → Compromise Risk Score
      ↓
Threat Intelligence Enrichment
      ↓
Combined Risk Scoring Engine
      ↓
SOC Automation / SOAR Workflow
      ↓
Human Analyst Review
      ↓
Incident Report + Feedback Loop
```

## Risk Level Thresholds

| Score | Risk Level | Action |
|---:|---|---|
| 0 – 39 | 🟢 Low | Continue monitoring |
| 40 – 69 | 🟡 Medium | Monitor session, flag for review |
| 70 – 99 | 🔴 High | Require MFA, escalate to SOC |
| 100+ | 🚨 Critical | Revoke session, reset password, open incident |

## Certification Context

| Week | Lab | Focus |
|---|---|---|
| Week 1 | Threat Landscape Analysis | Understanding how attacks work |
| Week 2 | Threat Detection Prototype | Designing detection logic |
| Week 3 | AI Security System Design | Full architecture from detection to response |

## Final Project Summary

This project designs an AI-powered security architecture for detecting and responding to phishing-based account takeover. The architecture connects email security, identity monitoring, user behavior analytics, threat intelligence, AI risk scoring, SOC automation, and human analyst review. It includes governance controls, failure point analysis, a full incident response playbook, and a feedback loop for continuous improvement.
