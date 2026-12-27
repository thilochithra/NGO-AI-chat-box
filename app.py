from urllib import response

from flask import Flask,send_file,request
from sentence_transformers import SentenceTransformer
from google import genai

app = Flask(__name__)
client=genai.Client()
model = SentenceTransformer("paraphrase-multilingual-miniLM-L12-V2")

with open("faq.txt",encoding="utf-8")as f:
   chunks = [line.strip() for line in f if line.strip()]
vectors = model.encode(chunks,normalize_embeddings=True)

@app.route('/')
def home():
    return       send_file('index.html')

@app.route("/chat", methods=['POST'])
def chat():
    msg=request.json["message"].lower()
    q=model.encode(msg,normalize_embeddings=True)
    scores = vectors @ q
    top=scores.argsort()[::-1][:3]
    info="\n".join(chunks[i] for i in top)
    prompt = f"""you are a helpful assistant for NGO. You are given the following information:\n{info}\n\nAnswer the question:{msg}"""  
    for name in ["gemini-3.8-flash","gemini-3.5-flash"]:
           try:
               res = client.models.generate_content(model=name,contents=prompt)
               return{"reply":res.text}
           except Exception as e:
                print("ERROR:",name,e)
           return{"reply":chunks[top[0]]}   
          
app.run()