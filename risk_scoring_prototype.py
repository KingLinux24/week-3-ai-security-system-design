"""
Account Takeover Risk Scoring Prototype
=========================================
AI-powered defense system simulation for Week 3 of the
AI for Cybersecurity Certification program.

Combines signals from email security, identity monitoring,
and user behavior analytics into a unified session risk score.
"""


# ---------------------------------------------------------------------------
# Signal definitions — maps each signal to its risk point value
# ---------------------------------------------------------------------------

SIGNAL_WEIGHTS = {
    # Email layer signals
    "phishing_email_quarantined":    25,  # Email was flagged at delivery
    "phishing_email_delivered":      10,  # Email passed initial filters
    "user_clicked_suspicious_link":  20,  # User interacted with suspicious URL
    "user_submitted_credentials":    30,  # User submitted form on external page

    # Identity and login signals
    "login_from_new_country":        25,  # Login location never seen before
    "unfamiliar_device":             20,  # Device fingerprint not recognized
    "impossible_travel":             35,  # Physically impossible location delta
    "failed_mfa_attempts":           20,  # MFA challenge failed one or more times
    "mfa_bypassed":                  35,  # MFA was not challenged or was relayed
    "risky_ip_address":              25,  # IP in threat intelligence feeds
    "login_outside_normal_hours":    10,  # Login at unusual time for this user

    # User behavior signals
    "large_file_download":           30,  # Unusual volume of data downloaded
    "new_email_forwarding_rule":     25,  # Forwarding rule to external address
    "sensitive_app_access":          25,  # Access to HR, Finance, Legal systems
    "bulk_email_sent_internally":    30,  # Mass internal email — lateral phishing
    "admin_action_performed":        30,  # Privilege escalation or admin operation
    "new_oauth_app_authorized":      20,  # New third-party app authorized
}

# ---------------------------------------------------------------------------
# Response thresholds
# ---------------------------------------------------------------------------

THRESHOLDS = {
    "critical": 100,
    "high":      70,
    "medium":    40,
    "low":        0,
}

RESPONSE_ACTIONS = {
    "critical": (
        "🚨 Critical Risk",
        "Revoke all sessions · Force password reset · "
        "Open incident ticket · Notify analyst immediately · "
        "Activate incident response playbook"
    ),
    "high": (
        "🔴 High Risk",
        "Require MFA re-authentication · Flag account for review · "
        "Escalate to SOC analyst · Begin elevated monitoring"
    ),
    "medium": (
        "🟡 Medium Risk",
        "Monitor session closely · Flag for analyst review · "
        "Consider step-up authentication"
    ),
    "low": (
        "🟢 Low Risk",
        "Continue monitoring · No immediate action required"
    ),
}


# ---------------------------------------------------------------------------
# Core functions
# ---------------------------------------------------------------------------

def calculate_risk_score(signals: dict) -> tuple[int, list[str]]:
    """
    Calculate the total risk score for a session given its signals.

    Args:
        signals: dict of signal names (str) to boolean values.

    Returns:
        Tuple of (total_score: int, triggered_signals: list[str])
    """
    score = 0
    triggered = []

    for signal, weight in SIGNAL_WEIGHTS.items():
        if signals.get(signal):
            score += weight
            triggered.append(f"{signal.replace('_', ' ').title()} (+{weight})")

    return score, triggered


def classify_risk(score: int) -> tuple[str, str, str]:
    """
    Map a numeric risk score to a risk tier, level label, and action.

    Args:
        score: integer risk score

    Returns:
        Tuple of (tier: str, level_label: str, action: str)
    """
    if score >= THRESHOLDS["critical"]:
        tier = "critical"
    elif score >= THRESHOLDS["high"]:
        tier = "high"
    elif score >= THRESHOLDS["medium"]:
        tier = "medium"
    else:
        tier = "low"

    label, action = RESPONSE_ACTIONS[tier]
    return tier, label, action


def analyse_session(name: str, signals: dict) -> dict:
    """
    Run the full risk analysis pipeline on a simulated session.

    Args:
        name: Scenario label
        signals: dict of signal flags

    Returns:
        Full result dict
    """
    score, triggered = calculate_risk_score(signals)
    tier, label, action = classify_risk(score)

    return {
        "scenario": name,
        "score": score,
        "tier": tier,
        "label": label,
        "action": action,
        "triggered_signals": triggered,
    }


def print_result(result: dict) -> None:
    """Pretty-print a single analysis result."""
    divider = "─" * 62
    print(divider)
    print(f"Scenario : {result['scenario']}")
    print(f"Score    : {result['score']} points")
    print(f"Level    : {result['label']}")
    print(f"Action   : {result['action']}")
    if result["triggered_signals"]:
        print("Signals  :")
        for s in result["triggered_signals"]:
            print(f"           • {s}")
    else:
        print("Signals  : None triggered — session appears clean")
    print()


# ---------------------------------------------------------------------------
# Test scenarios
# ---------------------------------------------------------------------------

TEST_SCENARIOS = [
    (
        "Scenario A — No Suspicious Activity",
        {
            "phishing_email_quarantined":    False,
            "phishing_email_delivered":      False,
            "user_clicked_suspicious_link":  False,
            "user_submitted_credentials":    False,
            "login_from_new_country":        False,
            "unfamiliar_device":             False,
            "impossible_travel":             False,
            "failed_mfa_attempts":           False,
            "mfa_bypassed":                  False,
            "risky_ip_address":              False,
            "login_outside_normal_hours":    False,
            "large_file_download":           False,
            "new_email_forwarding_rule":     False,
            "sensitive_app_access":          False,
            "bulk_email_sent_internally":    False,
            "admin_action_performed":        False,
            "new_oauth_app_authorized":      False,
        },
    ),
    (
        "Scenario B — Phishing Email Clicked, Suspicious Login",
        {
            "phishing_email_delivered":      True,
            "user_clicked_suspicious_link":  True,
            "login_from_new_country":        True,
            "unfamiliar_device":             True,
            "failed_mfa_attempts":           False,
            "large_file_download":           False,
            "new_email_forwarding_rule":     False,
        },
    ),
    (
        "Scenario C — Credential Submission + Impossible Travel",
        {
            "phishing_email_delivered":      True,
            "user_clicked_suspicious_link":  True,
            "user_submitted_credentials":    True,
            "impossible_travel":             True,
            "mfa_bypassed":                  True,
            "risky_ip_address":              True,
        },
    ),
    (
        "Scenario D — Post-Login Data Exfiltration",
        {
            "phishing_email_quarantined":    True,
            "login_from_new_country":        True,
            "unfamiliar_device":             True,
            "large_file_download":           True,
            "new_email_forwarding_rule":     True,
            "sensitive_app_access":          True,
        },
    ),
    (
        "Scenario E — Full Attack Chain (All Layers)",
        {
            "phishing_email_delivered":      True,
            "user_clicked_suspicious_link":  True,
            "user_submitted_credentials":    True,
            "login_from_new_country":        True,
            "unfamiliar_device":             True,
            "failed_mfa_attempts":           True,
            "large_file_download":           True,
            "new_email_forwarding_rule":     True,
            "sensitive_app_access":          True,
            "bulk_email_sent_internally":    True,
        },
    ),
    (
        "Scenario F — Insider Threat Behavior (Trusted Account)",
        {
            "phishing_email_delivered":      False,  # No phishing — insider
            "login_from_new_country":        False,  # Normal location
            "unfamiliar_device":             False,  # Known device
            "large_file_download":           True,   # Unusual data volume
            "sensitive_app_access":          True,   # Out-of-scope access
            "new_email_forwarding_rule":     True,   # Persistence mechanism
            "admin_action_performed":        True,   # Privilege abuse
        },
    ),
]


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    print("\n" + "=" * 62)
    print("  Account Takeover Risk Scoring Prototype")
    print("  Week 3 — AI Security System Design")
    print("  AI for Cybersecurity Certification")
    print("=" * 62 + "\n")

    results = []
    for name, signals in TEST_SCENARIOS:
        result = analyse_session(name, signals)
        print_result(result)
        results.append(result)

    # Summary table
    print("=" * 62)
    print("  SCENARIO SUMMARY")
    print("=" * 62)
    print(f"{'Scenario':<42} {'Score':>5}  {'Level'}")
    print("─" * 62)
    for r in results:
        short = r["scenario"].split("—")[1].strip()[:40] if "—" in r["scenario"] else r["scenario"][:40]
        print(f"{short:<42} {r['score']:>5}  {r['label']}")
    print()
    print("  Thresholds: Low 0–39 · Medium 40–69 · High 70–99 · Critical 100+")
    print()


if __name__ == "__main__":
    main()
