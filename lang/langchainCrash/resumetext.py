import google.generativeai as genai
from PyPDF2 import PdfReader



def pdfReader(upload_file):
    text=""
    pdf=PdfReader(upload_file)
    for i in pdf.pages:
        if i:
            text+=i.extract_text()
    return text

def modelCall(text):
    model=genai.GenerativeModel("gemini-1.5-flash")
    response=model.generate_content(text)
    print(response.text)
    
input_prompt="""
Hey Act Like a skilled or very experience ATS(Application Tracking System)
with a deep understanding of tech field,software engineering,data science ,data analyst
and big data engineer. Your task is to evaluate the resume based on the given job description.
You must consider the job market is very competitive and you should provide 
best assistance for improving thr resumes. Assign the percentage Matching based 
on Jd and
the missing keywords with high accuracy
resume:{text}
description:{jd}

I want the response in one single string having the structure
{{"JD Match":"%","MissingKeywords:[]","Profile Summary":""}}
"""

text=pdfReader('C:/Users/Manu/Desktop/myproject lastest/lang/functionalsample.pdf')
jd="Job Title: Human Resources Assistant Job Description: This position reports to the Human Resources (HR) director and interfaces with company managers and HR staff. Company XYZ is committed to an employee-orientated, high performance culture that emphasizes empowerment, quality, continuous improvement, and the recruitment and ongoing development of a superior workforce. The intern will gain exposure to these functional areas: HR Information Systems; Employee relations; Training and development; Benefits; Compensation; Organization development; Employment Specific responsibilities: - Employee orientation and training logistics and recordkeeping - Company-wide committee facilitation and participation - Employee safety, welfare, wellness and health reporting - Provide direct support to employees during implementation of HR services, policies and programs What skills will the intern learn: - Active participation in strategic planning process, including developing goals, objectives and processes - How to engage professionally in HR meetings and seminars with other HR professionals in the region - Gain experience with Human Resources Information system (HRIS) database management and record keeping - Application of HR law and compliance with governmental regulations Qualifications: - Proficient with Microsoft Word and Excel - General knowledge of employment law and practices - Able to maintain a high level of confidentiality - Effective oral and written management communication skills"
final_prompt=input_prompt.format(text=text,jd=jd)

modelCall(final_prompt)