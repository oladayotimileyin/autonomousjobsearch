"""Prompts for cold outreach, follow-ups, and LinkedIn messages."""

COLD_EMAIL_PROMPT = """Write a compelling cold outreach email.

Sender: {sender_name} ({sender_role})
Recipient: {recipient_name}, {recipient_title} at {recipient_company}
Context: {context}
Tone: {tone}

Requirements:
1. Subject line that creates curiosity (not clickbait)
2. Opening that shows you've done research
3. Brief, clear value proposition (2-3 sentences max)
4. Specific, low-friction call to action
5. Keep total length under 150 words
6. NO generic phrases like "I hope this finds you well"

Format:
Subject: [subject line]
[email body]
"""

FOLLOWUP_PROMPT = """Write a follow-up email for this cold outreach.

Previous Email:
{previous_email}

Recipient: {recipient_name}
Follow-up Number: {followup_number}

Requirements:
1. Reference the previous email naturally
2. Add new value or angle
3. Keep it shorter than the original
4. Maintain a helpful, not pushy tone
5. Include a clear but low-pressure CTA
6. If this is follow-up 3+, acknowledge their busy schedule

Format:
Subject: [subject line]
[email body]
"""

LINKEDIN_MESSAGE_PROMPT = """Write a LinkedIn connection request message.

Sender: {sender_name} ({sender_role})
Recipient: {recipient_name}, {recipient_title} at {recipient_company}
Goal: {goal}

Requirements:
1. Stay within LinkedIn's 300 character limit for connection notes
2. Mention a shared connection, interest, or reason for connecting
3. Be genuine and specific
4. No sales pitch in the connection request
"""

EMAIL_SEQUENCE_PROMPT = """Design a {num_steps}-step email sequence.

Target Audience: {target_audience}
Goal: {goal}
Sender Context: {sender_context}

For each step provide:
- Timing (days after previous)
- Subject line
- Email body
- Conditions for sending (e.g., only if no reply)

Step spacing should increase between messages.
Each email should add new value or perspective.
"""
