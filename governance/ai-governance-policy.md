# AI Governance Policy

**Application:** Streamlit Ollama Chatbot
**AI Model:** Llama 3.2
**Version:** 1.0
**Policy Owner:** AI Governance Manager

## 1. Purpose and Scope

This policy defines the rules for the responsible,
secure, and transparent use of the AI chatbot.

The application is based on the Streamlit Cookbook
project and uses a locally deployed Llama language model
through Ollama.

The chatbot provides general information and assistance.
It must not independently make high-risk decisions.

This policy is informed by NIST AI RMF and ISO/IEC 42001
principles. It does not claim formal compliance or certification.

## 2. Data Protection

The application must protect personally identifiable
information (PII).

The following controls are implemented:

- Email addresses are replaced with [EMAIL].
- Phone numbers are replaced with [PHONE].
- PII masking is performed before model processing.
- Original user messages are not stored in audit logs.
- Passwords, API keys, and tokens must not be logged.
- Users should avoid submitting confidential information.

The AI model runs locally through Ollama.

The privacy mechanism uses regular expressions and
does not detect every possible type of personal data.

## 3. Human Oversight

Sensitive decisions must require human review.

The following categories are subject to review rules:

- Financial decisions and loans.
- Credit and refund approval.
- Employment decisions.
- Medical decisions.
- Legal decisions.

When a request matches the review rules, the application
assigns the PENDING_REVIEW status and displays:

"This request requires human review."

The request is not sent to the AI model.

Human review is simulated in this educational application.
The keyword-based mechanism may not identify all
sensitive requests.

## 4. Transparency

Users must be informed that responses are generated
by an artificial intelligence model.

AI-generated responses may contain incorrect,
incomplete, or misleading information.

The application must notify users when:

- Personal information has been masked.
- Human review is required.
- AI response generation fails.

AI-generated responses must not be treated as
professional medical, financial, or legal decisions.

## 5. Audit Logging

The application records the following events:

- USER_REQUEST_RECEIVED
- PII_MASKED
- HUMAN_REVIEW_REQUESTED
- AI_RESPONSE_GENERATED
- GOVERNANCE_CONTROL_TRIGGERED
- AI_RESPONSE_FAILED

Each event contains:

- Timestamp in UTC.
- Event type.
- Unique request identifier.

Audit logs are stored locally in logs/audit.log.

Raw user messages and AI responses are not recorded
in the audit log.

Audit logs must not be uploaded to public repositories.

Access to logs should be restricted to authorized persons.

## 6. Incident Reporting

Users and developers should report governance or
security incidents to the project maintainer.

Examples of incidents include:

- Personal information disclosure.
- Failure of the PII masking mechanism.
- Failure of human oversight controls.
- Incorrect or harmful AI-generated responses.
- Unauthorized access to audit logs.
- Failed governance tests.

The incident response process includes:

1. Identify the incident.
2. Assess its impact and severity.
3. Contain the affected functionality.
4. Investigate the cause.
5. Implement corrective measures.
6. Update the risk register and governance controls.
7. Verify the corrections through automated tests.

Sensitive incident details must not be published
in public GitHub issues.
