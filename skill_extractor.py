SKILLS_DB = [

    "Python",
    "Machine Learning",
    "Deep Learning",
    "SQL",
    "Power BI",
    "Tableau",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Streamlit",
    "LangChain",
    "FAISS",
    "Transformers",
    "NLP",
    "Git",
    "GitHub"

]


def extract_skills(text):

    found_skills = []

    text_lower = text.lower()

    for skill in SKILLS_DB:

        if skill.lower() in text_lower:

            found_skills.append(skill)

    return list(set(found_skills))


if __name__ == "__main__":

    sample_text = """

    Python
    Machine Learning
    SQL
    Streamlit

    """

    skills = extract_skills(sample_text)

    print(skills)