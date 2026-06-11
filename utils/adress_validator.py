def validate_address(address):
    score = 100
    warnings = []

    if len(address.strip()) < 15:
        score -= 30
        warnings.append("Address is too short")

    if not any(ch.isdigit() for ch in address):
        score -= 20
        warnings.append("House number missing")

    if "," not in address:
        score -= 20
        warnings.append("Locality or city details missing")

    return score, warnings