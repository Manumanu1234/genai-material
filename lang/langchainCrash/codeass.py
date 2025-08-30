import requests
import json 

url="http://localhost:11434/api/generate"

headers={
    'Content-Type':'application/json'
}

def promptsending(prompt):
    history=[]
    history.append(prompt)
    final_prompt="\n".join(history)
    data={
    "model": "codemanu",
    "prompt":final_prompt,
    "stream":False
    }
    
    response=requests.post(url=url,headers=headers,data=json.dumps(data))
    
    if response.status_code==200:
        print("sucess")
        response=response.text
        data=json.loads(response)
        print(data['response'])
       
    else:
        print("error")
        

promptsending("write bubble sort code")