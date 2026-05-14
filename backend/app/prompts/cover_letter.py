"""Prompts for personalized cover letter generation."""

COVER_LETTER_PROMPT = """Write a personalized cover letter for this application.

Candidate Profile:
{user_profile}

Target Job:
Company: {company_name}
Role: {role_title}
Job Description: {job_description}

Tone: {tone}

Requirements:
1. Opening paragraph that grabs attention and mentions the specific role
2. Body paragraphs that connect candidate's experience to job requirements
3. Demonstrate knowledge of the company
4. Include specific examples and achievements
5. Close with enthusiasm and a call to action
6. Keep it to one page (3-4 paragraphs)
7. Match the requested tone throughout

Do NOT use generic filler phrases. Be specific and authentic.
"""

COVER_LETTER_CASUAL_PROMPT = """Write a casual, personable cover letter.

Candidate: {user_profile}
Company: {company_name}
Role: {role_title}
Job Description: {job_description}

Keep it conversational while still professional. Show personality.
Focus on culture fit and genuine enthusiasm for the role.
"""

COVER_LETTER_ENTHUSIASTIC_PROMPT = """Write an enthusiastic, high-energy cover letter.

Candidate: {user_profile}
Company: {company_name}
Role: {role_title}
Job Description: {job_description}

Show genuine excitement about the opportunity.
Highlight passion for the industry and company mission.
Include specific reasons why this role is exciting.
"""
