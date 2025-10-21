from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

from utils.main import chatbot_model
from utils.chatbot_db import load_chat_history,save_message
from utils.vector_db import embad_and_vector


def memory(userInput,user_id):
    

    chat_history=load_chat_history(user_id)
    

    context=embad_and_vector(userInput)

    # 1️⃣ Create chat template correctly
    chat_template = ChatPromptTemplate.from_messages([
        ("system", f"""
    You are a helpful assistant for the company Xer0bit and your name is BitBot.
    Use the following company documents to answer the user's question accurately.

    ### Company Knowledge:
    {context}

    Answer clearly, using the provided company data only.
    """),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{query}"),
        
    ])
 

    # 3️⃣ Build prompt with history and user input
    prompt = chat_template.invoke({
        "chat_history": chat_history,
        "query": userInput,
        "context":context
        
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
