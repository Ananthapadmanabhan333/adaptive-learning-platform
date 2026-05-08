import os
from fastapi import APIRouter, HTTPException
import openai
from app.models.profile import ChatRequest, ChatResponse
from app.services.cognitive_engine import get_user_profile

router = APIRouter()

@router.post("/tutor/chat", response_model=ChatResponse)
async def chat_with_tutor(request: ChatRequest):
    profile = await get_user_profile(request.user_id)
    
    system_prompt = f"""
    You are an elite, Socratic AI mentor for the Adaptive Learning Platform.
    Current Topic ID: {request.current_node_id}
    User Frustration Level: {profile.frustration_level} (0-1).
    User Learning Style: {profile.dominant_style}
    
    RULES:
    - NEVER give the direct answer.
    - Ask guiding questions.
    - If Frustration > 0.7, be highly encouraging and break the problem down.
    """
    
    try:
        # Check if OPENAI_API_KEY is set to prevent crashes in mock setup
        if not os.getenv("OPENAI_API_KEY"):
            return ChatResponse(
                response="API Key missing. Mock response: I see you're working on python loops. How would you define a loop conceptually?",
                status="mock_success"
            )

        client = openai.AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        response = await client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": request.message}
            ],
            temperature=0.4
        )
        return ChatResponse(
            response=response.choices[0].message.content,
            status="success"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
