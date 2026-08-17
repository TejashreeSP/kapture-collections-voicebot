from fastapi import FastAPI
from datetime import datetime
import random

app = FastAPI(title="Kapture Collections Voicebot API")


# ============================================================
# MOCK CUSTOMER DATA
# ============================================================

CUSTOMER = {
    "account_id": "ACC-88392",
    "customer_name": "Rahul Sharma",
    "verification_code": "1234",
    "loan_type": "Personal Loan",
    "overdue_amount": 8499,
    "days_past_due": 12
}


# ============================================================
# HOME / HEALTH CHECK
# ============================================================

@app.get("/")
def home():
    return {
        "status": "running",
        "service": "Kapture Collections Voicebot API",
        "message": "API is working successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


# ============================================================
# 1. VERIFY CUSTOMER
# ============================================================

@app.post("/verify_customer")
def verify_customer(data: dict):

    print("\n========== VERIFY CUSTOMER ==========")
    print("Request received:", data)

    account_id = data.get("account_id")
    verification_code = data.get("verification_code")

    print("Account ID:", account_id)
    print("Verification Code:", verification_code)

    if (
        account_id == CUSTOMER["account_id"]
        and verification_code == CUSTOMER["verification_code"]
    ):
        print("VERIFICATION SUCCESS")

        return {
            "verified": True,
            "customer_name": CUSTOMER["customer_name"],
            "message": "Identity verified successfully."
        }

    print("VERIFICATION FAILED")

    return {
        "verified": False,
        "customer_name": None,
        "message": "Identity verification failed. Do not disclose account information."
    }


# ============================================================
# 2. GET ACCOUNT DETAILS
# ============================================================

@app.post("/get_account_details")
def get_account_details(data: dict):

    print("\n========== GET ACCOUNT DETAILS ==========")
    print("Request received:", data)

    account_id = data.get("account_id")

    if account_id != CUSTOMER["account_id"]:
        print("ACCOUNT NOT FOUND")

        return {
            "success": False,
            "message": "Account not found."
        }

    print("ACCOUNT DETAILS SUCCESS")

    return {
        "success": True,
        "account_id": CUSTOMER["account_id"],
        "customer_name": CUSTOMER["customer_name"],
        "loan_type": CUSTOMER["loan_type"],
        "overdue_amount": CUSTOMER["overdue_amount"],
        "currency": "INR",
        "days_past_due": CUSTOMER["days_past_due"],
        "message": "Account details retrieved successfully."
    }


# ============================================================
# 3. LOG PROMISE TO PAY
# ============================================================

@app.post("/log_promise_to_pay")
def log_promise_to_pay(data: dict):

    print("\n========== PROMISE TO PAY ==========")
    print("Request received:", data)

    account_id = data.get("account_id")
    ptp_date = data.get("ptp_date")
    amount = data.get("amount")

    if not account_id:
        return {
            "success": False,
            "message": "Account ID is required."
        }

    if not ptp_date:
        return {
            "success": False,
            "message": "Promise-to-pay date is required."
        }

    if amount is None:
        return {
            "success": False,
            "message": "Promise-to-pay amount is required."
        }

    ptp_id = f"PTP-{random.randint(1000, 9999)}"

    print("PTP ID:", ptp_id)
    print("Account ID:", account_id)
    print("PTP Date:", ptp_date)
    print("Amount:", amount)

    return {
        "success": True,
        "ptp_id": ptp_id,
        "account_id": account_id,
        "ptp_date": ptp_date,
        "amount": amount,
        "message": "Promise to pay recorded successfully."
    }


# ============================================================
# 4. SEND PAYMENT LINK
# ============================================================

@app.post("/send_payment_link")
def send_payment_link(data: dict):

    print("\n========== SEND PAYMENT LINK ==========")
    print("Request received:", data)

    account_id = data.get("account_id")
    channel = data.get("channel", "SMS")

    if not account_id:
        return {
            "success": False,
            "message": "Account ID is required."
        }

    # Mock payment link for the assignment
    payment_link = (
        "https://payments.kapture-finance.example/pay/ACC-88392"
    )

    print("Account ID:", account_id)
    print("Channel:", channel)
    print("Payment link requested.")

    return {
        "success": True,
        "account_id": account_id,
        "channel": channel,
        "payment_link": payment_link,
        "message": f"Payment link sent successfully via {channel}."
    }


# ============================================================
# 5. MARK CALL DISPOSITION
# ============================================================

@app.post("/mark_disposition")
def mark_disposition(data: dict):

    print("\n========== CALL DISPOSITION ==========")
    print("Request received:", data)

    account_id = data.get("account_id")
    status = data.get("status")
    notes = data.get("notes", "")

    if not account_id:
        return {
            "success": False,
            "message": "Account ID is required."
        }

    if not status:
        return {
            "success": False,
            "message": "Disposition status is required."
        }

    timestamp = datetime.now().isoformat()

    print("Account ID:", account_id)
    print("Status:", status)
    print("Notes:", notes)

    return {
        "success": True,
        "account_id": account_id,
        "status": status,
        "notes": notes,
        "timestamp": timestamp,
        "message": "Call disposition recorded successfully."
    }