# Ask user for inputs
skills = input("Enter your skills (e.g., python, data, design): ").lower()
interests = input("Enter your interests (e.g., ai, creativity, business): ").lower()
goal = input("Enter your goal (e.g., job, freelance, startup): ").lower()

# Convert skills into list
skills_list = [skill.strip() for skill in skills.split(",")]

# Store suggestions
suggestions = []

# Improved logic

# AI roles
if "python" in skills_list or "ai" in interests:
    suggestions.append("AI Engineer")

# Data roles
if "data" in skills_list or "analysis" in interests:
    suggestions.append("Data Analyst")

# Design roles
if "design" in skills_list or "creativity" in interests:
    suggestions.append("UI/UX Designer")

# Business roles
if "startup" in goal or "business" in interests:
    suggestions.append("Entrepreneur / Product Manager")

# Output
if suggestions:
    print("\nBased on your profile, you can explore:")
    for role in suggestions:
        print("- " + role)
else:
    print("Try exploring general roles like Developer, Analyst, or Designer.")