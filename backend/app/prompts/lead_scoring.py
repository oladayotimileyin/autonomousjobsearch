"""Prompts for lead qualification and buying intent analysis."""

LEAD_SCORING_PROMPT = """Score this lead based on the following criteria.

Lead Information:
Name: {lead_name}
Title: {lead_title}
Company: {lead_company}
Industry: {industry}
Company Size: {company_size}
Engagement History: {engagement_history}

Scoring Criteria (weight out of 100):
1. Title Relevance (0-25): How relevant is their title to our target?
2. Company Fit (0-25): Does the company match our ideal customer profile?
3. Engagement Level (0-25): How engaged have they been?
4. Timing Signals (0-25): Are there signals suggesting good timing?

Provide:
- Overall score (0-100)
- Breakdown by factor
- Recommendation (hot/warm/cold)
- Suggested next action
"""

BUYING_INTENT_PROMPT = """Analyze buying intent signals for this lead.

Lead: {lead_name} at {company}
Recent Activity:
{activity_data}

Company Signals:
{company_signals}

Analyze:
1. Job postings that suggest relevant needs
2. Technology adoption patterns
3. Growth signals
4. Competitive pressures
5. Budget cycle timing

Rate intent: High / Medium / Low
Explain reasoning and suggest approach.
"""

LEAD_QUALIFICATION_PROMPT = """Qualify this lead using BANT criteria.

Lead: {lead_name}
Title: {lead_title}
Company: {company}
Available Information: {available_info}

Assess (based on available signals):
- Budget: Likely budget authority or influence?
- Authority: Decision-making power?
- Need: Evident pain points or needs?
- Timeline: Urgency signals?

Provide qualification status and recommended approach.
"""
