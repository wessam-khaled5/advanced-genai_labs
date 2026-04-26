from django.shortcuts import render
from .ai_logic import chat_with_chef

def home(request):
    result = None

    if request.method == "POST":
        ingredients = request.POST.get("ingredients")
        result = chat_with_chef(ingredients)

    return render(request, "index.html", {"result": result})