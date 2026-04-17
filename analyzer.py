from PyPDF2 import PdfReader

def extract_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def load_skills():
    roles = {}
    current_role = None

    with open("skills.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("["):
                current_role = line.strip("[]")
                roles[current_role] = []
            elif line:
                roles[current_role].append(line)

    return roles

def analyze_resume(text, skills):
    found = [skill for skill in skills if skill in text]
    missing = list(set(skills) - set(found))

    score = int((len(found) / len(skills)) * 100)

    return score, found, missing

def generate_feedback(score, missing):
    feedback = []

    if score < 40:
        feedback.append("Your resume is weak for this role. Add more relevant skills.")
    elif score < 70:
        feedback.append("Your resume is average. Improve with more projects and tools.")
    else:
        feedback.append("Good resume! You are close to job-ready.")

    if missing:
        feedback.append(f"Try adding: {', '.join(missing[:5])}")

    return feedback