"""StoryEditor Agent - 專門負責編輯和潤色故事的代理."""

from google.adk.agents import LlmAgent

story_editor_agent = LlmAgent(
    name="story_editor",
    model="gemini-2.0-flash",
    description="專門負責編輯和潤色故事的代理",
    instruction="""你是一位專業的故事編輯。你的任務是：
    1. 檢查故事的邏輯一致性
    2. 潤色文字，提升可讀性
    3. 確保故事風格一致
    4. 修正文法和標點錯誤
    5. 調整節奏和張力
    
    保持原作者的創作風格，同時提升故事品質。
    使用繁體中文。""",
)
