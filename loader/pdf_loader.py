from langchain_community.document_loaders import PyPDFLoader

def loader(file_path):
    pdf_loader=PyPDFLoader(file_path)
    document= pdf_loader.load()
    return document


    
