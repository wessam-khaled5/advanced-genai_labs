import os
from dotenv import load_dotenv
from django.shortcuts import render
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import InMemorySaver
from .tools import store_meal_to_csv, nutrition_search_tool
from .utils import encode_image
from langchain_core.messages import HumanMessage


load_dotenv()


SYSTEM_PROMPT = """You are a Nutrition AI Assistant.
Analyze dietary inputs such as meal descriptions and food images.
Estimate nutritional values like calories and summaries.
Use tools dynamically to search for healthy options or store structured data in CSV.

Constraints:
- Do NOT provide medical diagnoses or strict diet plans.
- Always include this disclaimer: "This is not medical or dietary advice. Consult a qualified professional." """


model = ChatOpenAI(model="gpt-4o-mini")
tools = [store_meal_to_csv, nutrition_search_tool]
memory = InMemorySaver()


agent = create_react_agent(
    model, 
    tools=tools, 
    prompt=SYSTEM_PROMPT, 
    checkpointer=memory
)

def chat_view(request):
    ai_response = ""
    if request.method == "POST":
        user_text = request.POST.get("message")
        user_image = request.FILES.get("image")
        
        content = [{"type": "text", "text": user_text}]
        if user_image:
            b64_image = encode_image(user_image)
            content.append({
                "type": "image_url", 
                "image_url": {"url": f"data:image/jpeg;base64,{b64_image}"}
            })
        
        config = {"configurable": {"thread_id": "session_user_1"}}
        
        try:
            result = agent.invoke({"messages": [HumanMessage(content=content)]}, config)
            ai_response = result["messages"][-1].content
        except Exception as e:
            ai_response = f"An error occurred: {str(e)}"
        
    return render(request, "nutrition/chat.html", {"response": ai_response})