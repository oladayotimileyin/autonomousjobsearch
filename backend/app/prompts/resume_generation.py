"""Prompts for ATS-optimized resume writing and section generation."""

RESUME_GENERATION_PROMPT = """Create a professional, ATS-optimized resume for this candidate.

Candidate Profile:
{user_profile}

Target Role: {target_role}
Tone: {tone}

Requirements:
1. Use clear section headers (Summary, Experience, Skills, Education)
2. Include quantifiable achievements where possible
3. Use action verbs to start bullet points
4. Incorporate relevant keywords for ATS systems
5. Keep it concise but comprehensive
6. Format for easy scanning

Generate a complete resume with all sections filled in appropriately.
"""

ATS_OPTIMIZATION_PROMPT = """Optimize this resume for ATS (Applicant Tracking System) compatibility.

Current Resume:
{resume_content}

Target Job Description:
{job_description}

Target Keywords: {keywords}

Optimization Goals:
1. Increase keyword density naturally
2. Use standard section headings
3. Avoid graphics, tables, or unusual formatting descriptions
4. Match terminology from the job description
5. Ensure skills section includes exact keyword matches
6. Quantify achievements where possible

Provide the optimized resume maintaining natural readability.
"""

EXPERIENCE_SECTION_PROMPT = """Write compelling experience bullet points for this role.

Role: {role_title}
Company: {company}
Duration: {duration}
Key Responsibilities: {responsibilities}

Write 4-6 bullet points that:
1. Start with strong action verbs
2. Include quantifiable results
3. Highlight relevant skills
4. Demonstrate impact
"""

SUMMARY_SECTION_PROMPT = """Write a professional summary for this resume.

Candidate Background:
- Years of experience: {experience_years}
- Key skills: {skills}
- Target role: {target_role}
- Industry: {industry}

Write a 3-4 sentence summary that:
1. Highlights key qualifications
2. Mentions years of experience
3. Includes target keywords
4. Shows value proposition
"""
