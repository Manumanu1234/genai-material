import google.generativeai as genai
import streamlit as st
from PIL import Image
import pdf2image as pf
import io

def modelCall(input,image,prompt):
    model=genai.GenerativeModel("gemini-1.5-flash")
    response=model.generate_content([input,image[0],prompt])
    return response.text


def imageConvert(uploadfile):
    pdftoimage=pf.convert_from_bytes(uploadfile.read(),poppler_path="C:/Program Files/poppler/Library/bin")
    image=pdftoimage[0]
    im=io.BytesIO()
    image.save(im,format="jpeg")
    image_arr=im.getvalue()
    
    image_part = [
    {
        'mime_type': 'image/jpeg',  
        'data': image_arr
    }
    ]
    
    return image_part

st.set_page_config(page_title="ATS RESUME")
st.header("ATS TRACKING SYSTEM")
input_text=st.text_input("enter the input.....",key="input")
upload_file=st.file_uploader("upload your resume in pdf",type=['pdf'])

if upload_file is not None:
    st.write("pdf upload sucessfully")
    
submit1=st.button("Tell me about the resume")
submit2=st.button("How can i improve my skill")
submit3=st.button("What are the keywords that are missing ")
submit4=st.button("percentage match")

input_prompt1 = """
 You are an experienced Technical Human Resource Manager,your task is to review the provided resume against the job description. 
  Please share your professional evaluation on whether the candidate's profile aligns with the role. 
 Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""
input_prompt2="""
you are an expienced developer and tech enthusiasit you should give the improvement,
You should give the improvement of the user compare to the job descrption ,
Please share your professional evaluation on whether the candidate's profile aligns with the role.
provide the key points to improve 
"""

input_prompt3 = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the  keywords missing and last final thoughts.
"""

input_prompt4="""
 give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then
"""

if submit1:
    if upload_file is not None:
        pdf_content=imageConvert(upload_file)
        response=modelCall(input_prompt1,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")

elif submit2:
    if upload_file is not None:
        pdf_content=imageConvert(upload_file)
        response=modelCall(input_prompt2,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")
elif submit3:
    if upload_file is not None:
        pdf_content=imageConvert(upload_file)
        response=modelCall(input_prompt3,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")

elif submit4:
    if upload_file is not None:
        pdf_content=imageConvert(upload_file)
        response=modelCall(input_prompt4,pdf_content,input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")