from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse,JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from utils.message_placeholder import memory
from chatbot_db import get_or_create_user,generate_session_token,load_chat_history




app = FastAPI()




# Template directory
templates = Jinja2Templates(directory="templates")

# Serve HTML page
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/start_session")
async def start_session(request:Request):
    data = await request.json() if await request.body() else {}
    session_token = data.get("session_token")

    if session_token:
        # 🔁 Reuse existing user
        user_id = get_or_create_user(session_token)
    else:
        # 🆕 Create new session
        session_token = generate_session_token()
        user_id = get_or_create_user(session_token)
    
    chat_history = []
    for msg in load_chat_history(user_id):
        if hasattr(msg, "content"):
            chat_history.append(msg.content)
        else:
            chat_history.append(str(msg))
     # ✅ Convert list of strings into structured messages
    structured_history = []
    for i, msg in enumerate(chat_history):
        role = "human" if i % 2 == 0 else "bot"
        structured_history.append({
            "role": role,
            "content": msg
        })
    print(structured_history)
    return JSONResponse({
        "session_token": session_token,
        "user_id": user_id,
        "chat_history":structured_history
    
    })
 #Handle form submission
#@app.post("/submit", response_class=HTMLResponse)
#async def submit(request: Request, userInput: str = Form(...)):
   # message = memory(userInput)
    #return templates.TemplateResponse("index.html", {"request": request, "message": message,"userInput": userInput})

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    print("/chat check point data",data)
    userInput = data.get("message")  # change from userInput → message
    session_token = data.get("token")
    user_id = get_or_create_user(session_token)
    reply = memory(userInput, user_id)


    return JSONResponse({"reply": reply})




