from langchain_community.document_loaders import PyPDFLoader

def load_resume(pdf_path):

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    return documents


if __name__ == "__main__":

    pdf_path = r"your_resume.pdf"

    docs = load_resume(pdf_path)

    print("Total Pages:", len(docs))