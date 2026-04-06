def build_prompt(skills, interests, goal):
    prompt = f"""
You are an AI Career Coach.

Based on the following user profile:
Skills: {skills}
Interests: {interests}
Goal: {goal}

Provide:
1. Best suitable AI-related career role
2. Key skills to improve
3. A simple 30-day learning roadmap

Keep the answer clear and structured.
"""
    return prompt