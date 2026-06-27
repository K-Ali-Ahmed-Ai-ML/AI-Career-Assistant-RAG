import re

def clean_resume_text(text):

    # Join characters that are separated by spaces
    text = re.sub(r'(?<=\w)\s(?=\w)', '', text)

    # Fix email formatting
    text = text.replace("@gmail.com", " @gmail.com ")
    text=text.replace(" @","@")
    text=text.replace(" . ",".")
    text=text.replace(" gmail","gmail")
    text=text.replace(" . com",".com")
    text=text.replace("AHMED8448065822","AHMED 8448065822")
    text=text.replace("822ahmed","822 ahmed")
    text=text.replace(".comDaryaganj",".com Daryaganj")
    return text

def extract_email(text):

    email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(email_pattern, text)

    if match:
        return match.group()

    return "Not Found"


def extract_phone(text):

    phone_pattern = r'(\+91[-\s]?)?[6-9]\d{9}'

    match = re.search(phone_pattern, text)

    if match:
        return match.group()

    return "Not Found"
