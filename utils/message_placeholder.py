from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

from main import chatbot_model
from chatbot_db import load_chat_history,save_message


def memory(userInput,user_id):
    

    chat_history=load_chat_history(user_id)
    

    

    # 1️⃣ Create chat template correctly
    chat_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful customer support agent.dont repeat my info until I ask any question"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{query}")
    ])
 

    # 3️⃣ Build prompt with history and user input
    prompt = chat_template.invoke({
        "chat_history": chat_history,
        "query": userInput
    })

    # 4️⃣ Generate AI response from model
    output = chatbot_model(prompt)

    # 5️⃣ Update history (add user + AI messages)
    chat_history.append(HumanMessage(content=str(userInput)))
    chat_history.append(AIMessage(content=str(output)))
    
    # 6️⃣ Save updated chat history back to db
    
    save_message(user_id, "human",str(userInput ))
    save_message(user_id, "ai", str(output))

    # 7️⃣ Return AI response
    return output
