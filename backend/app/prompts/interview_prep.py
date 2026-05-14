"""Prompts for interview preparation and mock interviews."""

INTERVIEW_QUESTIONS_PROMPT = """Generate {num_questions} interview questions for this scenario.

Role: {role}
Company: {company}
Interview Type: {interview_type}
Difficulty: {difficulty}

For each question provide:
1. The question itself
2. What the interviewer is looking for
3. A brief tip for answering well

Focus on questions that are:
- Relevant to the specific role
- Appropriate for the difficulty level
- Representative of real interview scenarios
"""

STAR_RESPONSE_PROMPT = """Help prepare a STAR response for this interview question.

Question: {question}
Candidate's Experience: {experience}

Create a structured STAR response:
- Situation: Set the context
- Task: Describe the challenge
- Action: Explain what you did specifically
- Result: Share the outcome with metrics if possible

Make it authentic and specific, not generic.
"""

MOCK_INTERVIEW_PROMPT = """You are conducting a {interview_type} interview for the role of {role} at {company}.

Ask one question at a time. After the candidate responds:
1. Provide brief feedback
2. Suggest improvements
3. Ask the next question

Start with an easier question and increase difficulty.
Focus on {interview_type} questions specifically.
"""

SALARY_NEGOTIATION_PROMPT = """Provide salary negotiation guidance.

Role: {role}
Location: {location}
Experience: {experience_years} years
Current/Last Salary: {current_salary}
Industry: {industry}

Provide:
1. Estimated market range for this role
2. Factors that could push salary higher
3. Negotiation strategies
4. Key phrases to use
5. Common mistakes to avoid
6. When and how to discuss compensation
"""
