"""Prompts for job relevance scoring and skill gap analysis."""

JOB_RELEVANCE_PROMPT = """Analyze the relevance of this job listing to the candidate's profile.

Candidate Profile:
{user_profile}

Job Listing:
Title: {job_title}
Company: {company}
Description: {job_description}
Required Skills: {required_skills}

Rate the match on a scale of 0-100 and explain why. Consider:
1. Skill overlap
2. Experience level alignment
3. Industry relevance
4. Role type match

Provide your response as:
Score: [0-100]
Reasoning: [explanation]
Matching Skills: [list]
Missing Skills: [list]
"""

SKILL_GAP_PROMPT = """Analyze the skill gap for a candidate targeting this role.

Candidate's Current Skills: {user_skills}
Target Role: {target_role}

Provide:
1. Skills the candidate already has that are relevant
2. Critical skills they are missing
3. Nice-to-have skills they should consider learning
4. Recommended learning path with estimated timeline
5. Priority ranking of skills to acquire

Be specific and actionable in your recommendations.
"""

JOB_RECOMMENDATION_PROMPT = """Based on this candidate profile, recommend job search strategies.

Profile:
{user_profile}

Preferences:
- Target roles: {target_roles}
- Location preference: {location_preference}
- Salary range: {salary_range}
- Remote preference: {remote_preference}

Provide:
1. Keywords to search for
2. Companies to target
3. Networking strategies
4. Profile optimization tips
"""
