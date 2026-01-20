def calculate_severity(affected_count):
    if affected_count == 0:
        return "LOW"
    if affected_count <= 2:
        return "MEDIUM"
    if affected_count <= 4:
        return "HIGH"
    return "CRITICAL"
