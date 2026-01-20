from .severity import calculate_severity

def analyze(failed, affected):
    severity = calculate_severity(len(affected))
    return {
        "failed_service": failed,
        "affected_services": list(affected),
        "severity": severity
    }
