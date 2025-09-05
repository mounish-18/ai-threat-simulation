def dread_score(threat):
    # Mock scoring: assign arbitrary scores for demonstration
    scores = {
        "Spoofing": 7,
        "Tampering": 8,
        "Repudiation": 5,
        "Information Disclosure": 9,
        "Denial of Service": 6,
        "Elevation of Privilege": 8
    }
    return scores.get(threat, 0)
def generate_markdown_report(app_name, threats):
    md = f"# Threat Model Report for {app_name}\n\n"
    md += "| Threat Category | Description | DREAD Score |\n"
    md += "|-----------------|-------------|-------------|\n"
    for threat in threats:
        desc = STRIDE_CATEGORIES.get(threat, "N/A")
        score = dread_score(threat)
        md += f"| {threat} | {desc} | {score} |\n"
    return md
# Example usage
if __name__ == "__main__":
    app_name = "Example Web App"
    app_type = "Web Application"
    auth_method = "Password"
    internet_facing = True
    sensitive_data = True
    threats = generate_threats(app_type, auth_method, internet_facing, sensitive_data)
    report = generate_markdown_report(app_name, threats)
    print(report)
