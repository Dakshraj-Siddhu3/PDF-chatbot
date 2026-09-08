import pypdf as p 

def extracting_text(pdf_path):
    text = ""
    reader = p.PdfReader(pdf_path)
    for page in reader.pages:  #the whole data of pdf is in reader object, we use the pages func to get the pages 
        text += page.extract_text()
        text += "\n" #for next line i guess
    return text






