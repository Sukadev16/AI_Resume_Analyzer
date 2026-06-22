# job_matcher.py

def find_missing_skills(resume_skills, job_skills):

    missing = []

    for skill in job_skills:

        if skill not in resume_skills:

            missing.append(skill)

    return missing


if __name__ == "__main__":

    resume_skills = [

        "Python",
        "Machine Learning",
        "SQL",
        "Power BI"

    ]


    job_skills = [

        "Python",
        "Machine Learning",
        "SQL",
        "Deep Learning",
        "TensorFlow",
        "LangChain"

    ]


    missing = find_missing_skills(

        resume_skills,

        job_skills

    )


    print("Missing Skills:\n")

    for skill in missing:

        print(skill)