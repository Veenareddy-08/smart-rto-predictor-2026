def get_recommendations(level):

    if level == "HIGH":
        return [
            "Call customer before shipping",
            "Verify address",
            "Use trusted courier",
            "Send OTP confirmation"
        ]

    elif level == "MEDIUM":
        return [
            "Verify address",
            "Send confirmation SMS"
        ]

    return ["Proceed normally"]