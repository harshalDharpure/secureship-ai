def run(choice):
    artifacts = {"approved": {"signed": True, "critical_vulnerabilities": 0, "sbom": True}, "unsafe": {"signed": False, "critical_vulnerabilities": 2, "sbom": False}}
    if choice not in artifacts: raise ValueError("Unknown scenario")
    a = artifacts[choice]; reasons = []
    if not a["signed"]: reasons.append("Signature absent")
    if a["critical_vulnerabilities"]: reasons.append("Critical vulnerabilities reported")
    if not a["sbom"]: reasons.append("SBOM absent")
    return {"artifact_metadata": a, "decision": "BLOCK" if reasons else "ALLOW", "reasons": reasons, "verification": "Demonstration metadata only; no artifact scanned"}
