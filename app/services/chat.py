from sqlalchemy.orm import session
from datetime import datetime 
from app.schemas.schemas import (
    ChatCreate,
    ExsistingChat
)
import asyncio
import logging
from langchain.messages import HumanMessage, SystemMessage, AIMessage
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from app.services.user import get_user
from app.models.model import (
    Chat,
    History,
    Project
)
from groq import AsyncGroq
from ragas.metrics.collections import faithfulness
from ragas.llms import llm_factory

logger = logging.getLogger(__name__)

def get_chat(chat_id: int, db: session):
    chat = db.query(Chat).filter(Chat.id == chat_id).first()
    return  ExsistingChat(
                id = chat.id,
                user_id = chat.user_id,
                ai_model = chat.ai_model,
                temp = chat.temp,
                created_at = str(chat.created_at)
            )

def get_history(chat_id, db):
    message_history = []
    histories = db.query(History).filter(History.chat_id == chat_id).all()
    for history in histories:
        
        message_history.append({"role":"system", "content":history.system_message})
        message_history.append({"role":"user", "content":history.human_message})
        message_history.append({"role":"assistant", "content":history.ai_message})
    return message_history

# def get_full_history(user_id, db):
#     chat_history = []
#     chats = db.query(Chat).filter(Chat.user_id == user_id).all()
#     for chat in chats:
#         history = get_history(chat.id, db)
#         chat_history.append({"id":chat.id, "context": chat.context, "content":history})
#     return chat_history


def chat_context(user_id, db):
    chat_history = []
    chats = db.query(Chat).filter(Chat.user_id == user_id).all()
    for chat in chats:
        history = get_history(chat.id, db)
        chat_history.append({"id":chat.id, "context": chat.context, "content":history})
    return chat_history

async def evaluate_response(user_query, context, response):
    llm = llm_factory("openai/gpt-oss-120b", client=AsyncGroq)
    metric = faithfulness(llm=llm)
    eval_response = await metric.ascore(
        user_input = user_query,
        response = response,
        retrieved_contexts = context 
    )
    return eval_response
    
    

def chat_with_llm(chat_history:list):
    load_dotenv()
    llm = init_chat_model("openai/gpt-oss-120b", model_provider="groq", temperature=0.7, max_tokens=500)
    message = chat_history
    # for chat in llm.stream(message):
    #     yield chat.content
    response = llm.invoke(message);
    # response = llm.invoke([HumanMessage(content="hi my name is sandhya")])
    reply = {
        "content": response.content, 
        "prompt_token": response.usage_metadata["input_tokens"], 
        "output_token": response.usage_metadata["output_tokens"], 
        "total_token": response.usage_metadata["total_tokens"],
        "time_taken": response.response_metadata["token_usage"]["total_time"]}
    return reply

def project_create(project_id: int, project_name: str,db: session):
    if project_id:
        return None
    project = Project(
        project_name = project_name
    )
    db.add(project)
    db.flush()
    db.commit()
    

def chat_create(chat: ChatCreate,context,user_query , db: session):
    
    if get_user(chat.user_id, db) is None or chat.human_message is None:
        return "user or message not found, create a user first and supply the prompt"
    existing_chat = None
    chat_history = []
    "You are an AI assistent" if chat.system_message is None else chat.system_message
    if chat.chat_id is not None and chat.chat_id != "":
        existing_chat = get_chat(chat.chat_id, db)
        if existing_chat is not None:
            chat_history = get_history(chat.chat_id, db)
    if existing_chat is None or chat.chat_id is None or chat.chat_id == "":
        existing_chat = Chat(
            user_id = chat.user_id,
            ai_model = "model",
            temp = "temp",
            context = chat.human_message[:40],
            created_at = datetime.now()
        )
        db.add(existing_chat)
        db.flush()
        
    if existing_chat:
        chat_history.append(SystemMessage(chat.system_message))
        chat_history.append(HumanMessage(chat.human_message))
        response = chat_with_llm(chat_history)
        asyncio.run(evaluate_response(user_query, context, response))   
        chat_id = existing_chat.id
        
        chat_history = History(
            chat_id = existing_chat.id,
            system_message = chat.system_message,
            human_message = chat.human_message,
            ai_message = response["content"],
            prompt_token = response["prompt_token"],
            output_token = response["output_token"],
            total_time_taken= response["time_taken"]
            )

        db.add(chat_history)
        db.flush()
        db.commit()

        data= {"chat_id": chat_id, "response": response["content"]}
        logger.info("history stored in database")
        return data
    return "something went wrong"




# {
#   "content": "Hello Sandhya! It's nice to meet you. Is there something I can help you with or would you like to chat?",
#   "additional_kwargs": {},
#   "response_metadata": {
#     "token_usage": {
#       "completion_tokens": 27,
#       "prompt_tokens": 41,
#       "total_tokens": 68,
#       "completion_time": 0.047758885,
#       "completion_tokens_details": null,
#       "prompt_time": 0.003694868,
#       "prompt_tokens_details": null,
#       "queue_time": 0.162606779,
#       "total_time": 0.051453753
#     },
#     "model_name": "llama-3.3-70b-versatile",
#     "system_fingerprint": "fp_45180df409",
#     "service_tier": "on_demand",
#     "finish_reason": "stop",
#     "logprobs": null,
#     "model_provider": "groq"
#   },
#   "type": "ai",
#   "name": null,
#   "id": "lc_run--019f9f61-0358-7620-b45b-8b6e0deb812f-0",
#   "tool_calls": [],
#   "invalid_tool_calls": [],
#   "usage_metadata": {
#     "input_tokens": 41,
#     "output_tokens": 27,
#     "total_tokens": 68
#   }
# }