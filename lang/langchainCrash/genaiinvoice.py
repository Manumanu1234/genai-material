genai_api="AIzaSyBSirwznYT48ATjBckrPX6bDImkVNlA3GQ"
from PIL import Image
import io
import google.generativeai as genai
genai.configure(api_key=genai_api)
img=Image.open('Screenshot (48).png')
image_byte_arr=io.BytesIO()
img.save(image_byte_arr,format="PNG")
byte_value=image_byte_arr.getvalue()
image_part=[{
    'mime_type': 'image/png',  
    'data': byte_value}
]
input="what is the company name ?"
prompt="you are a genius image assistent you should give the answer of user question based on the image"
model=genai.GenerativeModel("gemini-1.5-flash")
response=model.generate_content([input,image_part[0],prompt])
print(response.text)