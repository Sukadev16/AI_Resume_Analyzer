# agent.py

def get_resume_insights(skills, ats_score, missing_skills):

    result = {}

    result["Skills"] = skills

    result["ATS Score"] = f"{ats_score}%"

    result["Missing Skills"] = missing_skills


    if len(missing_skills) > 0:

        result["Recommendation"] = (

            "Learn these skills: "

            + ", ".join(missing_skills)

        )

    else:

        result["Recommendation"] = (

            "Excellent Resume Match!"

        )

    return result



if __name__ == "__main__":

    skills = [

        "Python",

        "Machine Learning",

        "SQL"

    ]


    ats_score = 82


    missing_skills = [

        "TensorFlow",

        "LangChain"

    ]


    insights = get_resume_insights(

        skills,

        ats_score,

        missing_skills

    )


    print(insights)