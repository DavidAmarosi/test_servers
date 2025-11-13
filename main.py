from fastapi import FastAPI
import uvicorn
import json

app = FastAPI()
@app.get("/test")
def get():
      return {"msg" "hi from test"}

@app.get("/test/{name}")
def get_name(name):
    with open("names.txt","w") as f:
         f.write(name)
         return { "msg": "saved user"}
         

    
@app.post("/caesar")
def Caesar(Body:dict):
    text = Body["text"]
    num_of_text = Body["offset"]
    text1 = text.lower()
    result = ""
    listi_of_leters = [
        "a", "b", "c", "d", "e", "f",
        "g", "h", "i", "j", "k", "l", "m",
        "n", "o", "p", "q", "r", "s", "t",
        "u", "v", "w", "x", "y", "z"]

    for letter in text1:
            if letter.isalpha():
                    
                index = listi_of_leters.index(letter)
                letter = listi_of_leters[(index+num_of_text)% 25]
                result += letter
                print(index)
                
            else:
                result += letter



    return  { "encrypted_text": result }
  
@app.get("/fence/{name}")
def Fence(name):
    result1 =""
    result2 = ""
    for index,letter in enumerate(name):
            if index % 2 == 0:
               result1 += letter
            if index % 2 == 1:
                result2 +=letter
               
    result = result1+result2
                      
    return { "encrypted_text": result } 
  
     
@app.post("/fence/decrypt")
def Fence():
    result = ""
    result1 =""
    result2 = ""
    num1 =  len(text)% 2
    if len(text)% 2 == 0:
         for num in range(num1):
            result1 += text[num]
        
            
              
         
    for letter in text():
     len(text)

     return { "decrypted": result }
     pass
