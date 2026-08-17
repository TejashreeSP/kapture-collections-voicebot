# Kapture Finance – Maya Collections Voicebot

## 1. Project Overview

Maya is an outbound Voice AI collections assistant designed for Kapture Finance.

The agent handles customer authentication, overdue EMI conversations,
Promise-to-Pay collection, payment-link requests, edge cases, and final
call disposition.

The main design principle is that customer account or debt information
must never be disclosed before successful identity verification.

## 2. Architecture

Customer
↓
Telephony / Vapi
↓
Speech-to-Text
↓
LLM / Conversation Orchestrator
↓
Mock API Tools
↓
Text-to-Speech
↓
Customer

The mock backend is implemented using Python/FastAPI and exposed to Vapi
through a public tunnel during development.

## 3. Technology Used

- Vapi
- OpenAI LLM
- Deepgram Speech-to-Text
- Voice TTS
- Python
- FastAPI
- REST APIs
- SQLite / mock data
- Cloudflare tunnel / ngrok

## 4. Authentication

The demo environment contains one seeded customer:

- Account ID: ACC-88392
- Verification Code: 1234
- Customer: Rahul Sharma
- Loan Type: Personal Loan
- Overdue EMI: ₹8,499
- Days Past Due: 12

The verification API validates the supplied credentials.

The bot does not disclose account information until the verification
endpoint returns successful verification.

## 5. Tools

The assistant uses five tools:

1. Verify Customer
2. Get Account Context
3. Log Promise To Pay
4. Send Payment Link
5. Mark Disposition

## 6. Main Conversation Flow

Greeting
→ Identity verification
→ Account context
→ Customer intent
→ Resolution
→ Final disposition
→ Call termination

## 7. Successful PTP Flow

The customer is authenticated before account information is disclosed.

The customer confirms a payment amount and date.

The Promise-to-Pay tool records the commitment.

If requested, the payment-link tool sends a mock SMS payment link.

The final disposition is recorded before the call ends.

## 8. Already Paid Flow

After successful authentication, if the customer says the EMI was already
paid, the bot does not pressure the customer to make another payment.

The call is recorded with an already-paid disposition.

## 9. Security and Compliance

- No debt disclosure before authentication.
- No third-party debt disclosure.
- Do-not-call requests are respected.
- The bot does not threaten or harass customers.
- Tool results are required before claiming an action succeeded.
- Customer information is not invented.
- Monetary values are treated as Indian Rupees (INR).

## 10. Debugging

During development, tool-calling issues were debugged by checking Vapi
tool configurations, webhook URLs, request payloads, and FastAPI server logs.

One issue involved the final call disposition not executing consistently.
The system prompt was updated to make Mark Disposition mandatory before
ending a normal completed call.

## 11. Testing

Test cases cover:

- Successful Promise-to-Pay
- Already Paid
- Invalid Authentication
- Do Not Call
- Payment Dispute

## 12. Future Improvements

- Multiple customer records
- Production payment gateway integration
- Human-agent escalation
- Hindi/English bilingual conversations
- Automated evaluation
- Production monitoring and analytics