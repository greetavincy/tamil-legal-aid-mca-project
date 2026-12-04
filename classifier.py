def classify_problem(problem):

    text = problem.lower()

    consumer_keywords = [
        "refund",
        "defective",
        "damaged product",
        "shop",
        "seller",
        "replacement",
        "warranty",
        "fraud",
        "cheated",
        "service",
        "பணம் திரும்ப",
"பொருள் சேதம்",
"ஏமாற்றம்",
"பழுதான பொருள்"
    ]

    tenant_keywords = [
        "rent",
        "rental",
        "tenant",
        "landlord",
        "house owner",
        "security deposit",
        "eviction",
        "rental agreement",
        "advance amount",
        "house",
        "வாடகை",
"வீட்டு உரிமையாளர்",
"முன்பணம்",
"வீடு காலி"
    ]

    consumer_score = 0
    tenant_score = 0

    for word in consumer_keywords:
        if word in text:
            consumer_score += 1

    for word in tenant_keywords:
        if word in text:
            tenant_score += 1

    if consumer_score > tenant_score:
        return "Consumer Law"

    elif tenant_score > consumer_score:
        return "Tenant Law"

    else:
        return "Other / Unclear"