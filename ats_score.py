from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_ats_score(resume_text, job_description):

    texts = [resume_text, job_description]

    cv = CountVectorizer()

    matrix = cv.fit_transform(texts)

    similarity = cosine_similarity(matrix)[0][1]

    score = round(similarity * 100, 2)

    return score


if __name__ == "__main__":

    resume = """

    Python
    Machine Learning
    SQL
    Power BI
    Streamlit

    """

    job = """

    Looking for candidate with

    Python

    Machine Learning

    SQL

    Deep Learning

    """

    score = calculate_ats_score(
        resume,
        job
    )

    print("ATS Score:", score, "%")