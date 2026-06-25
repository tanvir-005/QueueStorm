from app.models import TicketResponse

CASE_RULES = {
    "wrong_transfer": [
        "wrong number",
        "wrong recipient",
        "wrong transfer",
        "sent to wrong",
        "mistakenly sent",
    ],

    "payment_failed": [
        "payment failed",
        "transaction failed",
        "balance deducted",
        "money deducted",
        "payment unsuccessful",
    ],

    "refund_request": [
        "refund",
        "money back",
        "return my money",
        "cancel transaction",
    ],

    "phishing_or_social_engineering": [
        "otp",
        "pin",
        "password",
        "verification code",
        "scam",
        "fraud",
        "called me",
        "sms asking",
    ],
}

CASE_DETAILS = {
    "wrong_transfer": {
        "severity": "high",
        "department": "dispute_resolution",
        "summary": "Customer reports sending money to the wrong recipient and requests assistance.",
        "confidence": 0.95,
    },

    "payment_failed": {
        "severity": "high",
        "department": "payments_ops",
        "summary": "Customer reports a failed payment with possible balance deduction.",
        "confidence": 0.94,
    },

    "refund_request": {
        "severity": "low",
        "department": "customer_support",
        "summary": "Customer requests a refund for a recent transaction.",
        "confidence": 0.92,
    },

    "phishing_or_social_engineering": {
        "severity": "critical",
        "department": "fraud_risk",
        "summary": "Customer reports a suspected phishing or social engineering attempt.",
        "confidence": 0.99,
    },

    "other": {
        "severity": "low",
        "department": "customer_support",
        "summary": "Ticket received and requires general support.",
        "confidence": 0.50,
    },
}

def normalize(text: str) -> str:
    return text.lower().strip()

def detect_case(message: str) -> str:
    message = normalize(message)

    for case_type, keywords in CASE_RULES.items():
        for keyword in keywords:
            if keyword in message:
                return case_type

    return "other"


def classify(ticket_id: str, message: str) -> TicketResponse:
    case_type = detect_case(message)

    info = CASE_DETAILS[case_type]

    return TicketResponse(
        ticket_id=ticket_id,
        case_type=case_type,
        severity=info["severity"],
        department=info["department"],
        agent_summary=info["summary"],
        human_review_required=(
            case_type == "phishing_or_social_engineering"
            or info["severity"] == "critical"
        ),
        confidence=info["confidence"],
    )