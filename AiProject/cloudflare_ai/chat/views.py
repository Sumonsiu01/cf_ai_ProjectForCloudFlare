from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Conversation
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY missing. Set it in .env")

client = OpenAI(api_key=api_key)

def home(request):
    return render(request, 'chat.html')

class ChatAPIView(APIView):
    def post(self, request):
        user_input = request.data.get("message")
        user_id = request.data.get("user_id", "default_user")

        ai_response = call_llm(user_input)

        # Save conversation
        Conversation.objects.create(
            user_id=user_id,
            message=user_input,
            ai_response=ai_response
        )

        return Response({"response": ai_response})

def call_llm(message):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[Mock GPT Response due to error]: {str(e)}"
