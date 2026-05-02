import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
sys.path.append(BASE_DIR)

from django.shortcuts import render
from django.http import JsonResponse
from agent import run_agent

def chat_page(request):
    if request.method == "POST":
        user_input = request.POST.get("q")
        response = run_agent(user_input)
        return JsonResponse({"response": response})

    return render(request, "chat.html")