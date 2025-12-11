"""
Story Book 測試腳本 - 使用 ADK Runtime 測試代理

使用方式：
    python test_agent.py
"""

import asyncio
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from story_book.agent import root_agent


async def test_story_generation():
    """測試故事生成流程."""
    print("=" * 60)
    print("Story Book 測試")
    print("=" * 60)
    
    # 建立 Session 服務
    session_service = InMemorySessionService()
    
    # 建立 Session
    session = await session_service.create_session(
        app_name="story_book",
        user_id="test_user",
    )
    
    print(f"Session ID: {session.id}")
    print(f"Agent: {root_agent.name}")
    print("-" * 60)
    
    # 建立 Runner
    runner = Runner(
        agent=root_agent,
        app_name="story_book",
        session_service=session_service,
    )
    
    # 測試輸入
    test_prompt = "太空貓咪冒險"
    print(f"\n🎯 測試輸入: {test_prompt}\n")
    print("-" * 60)
    
    # 建立使用者訊息
    user_content = types.Content(
        role="user",
        parts=[types.Part(text=test_prompt)],
    )
    
    # 執行代理
    print("🚀 開始執行...\n")
    
    final_response = ""
    event_count = 0
    
    async for event in runner.run_async(
        user_id="test_user",
        session_id=session.id,
        new_message=user_content,
    ):
        event_count += 1
        
        # 取得作者（哪個代理產生的）
        author = getattr(event, 'author', 'unknown')
        
        # 處理內容
        if hasattr(event, 'content') and event.content:
            if hasattr(event.content, 'parts'):
                for part in event.content.parts:
                    # 文字內容
                    if hasattr(part, 'text') and part.text:
                        print(f"[{author}] {part.text[:200]}..." if len(part.text) > 200 else f"[{author}] {part.text}")
                        final_response += part.text
                    
                    # 函數呼叫
                    if hasattr(part, 'function_call') and part.function_call:
                        func_name = part.function_call.name
                        print(f"\n🔧 [{author}] 呼叫工具: {func_name}")
                    
                    # 函數回應
                    if hasattr(part, 'function_response') and part.function_response:
                        func_name = part.function_response.name
                        print(f"📦 [{author}] 工具回應: {func_name}")
    
    print("\n" + "-" * 60)
    print(f"📊 總事件數: {event_count}")
    print("✅ 測試完成!")
    print("=" * 60)
    
    return final_response


async def test_with_timeout():
    """帶超時的測試."""
    try:
        result = await asyncio.wait_for(
            test_story_generation(),
            timeout=180.0  # 3 分鐘超時（圖片生成可能需要更長時間）
        )
        return result
    except asyncio.TimeoutError:
        print("\n⚠️ 測試超時（180秒）")
        return None


if __name__ == "__main__":
    print("\n🐱 Story Book Agent 測試\n")
    asyncio.run(test_with_timeout())
