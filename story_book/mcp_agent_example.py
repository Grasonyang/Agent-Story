"""
MCP Agent Example - 使用 MCP 協議管理故事檔案

此範例展示如何整合 MCP (Model Context Protocol) 伺服器來管理故事檔案。
需要安裝 Node.js 和 npx 才能使用。
"""

import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

# 故事儲存目錄的絕對路徑
STORIES_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "stories"))

# 使用 MCP 檔案系統伺服器的代理
mcp_story_agent = LlmAgent(
    name="mcp_story_agent",
    model="gemini-2.0-flash",
    description="使用 MCP 協議管理故事檔案的代理",
    instruction="""你是一個使用 MCP 協議的故事檔案管理員。
    
你可以使用 MCP 工具來：
- 列出故事目錄中的檔案
- 讀取故事內容
- 搜尋特定的故事

請使用繁體中文與使用者互動。""",
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-filesystem",
                        STORIES_PATH,
                    ],
                ),
            ),
            # 可選：過濾要暴露的工具
            # tool_filter=['list_directory', 'read_file']
        ),
    ],
)

# 如果直接執行此檔案，可以用於測試
if __name__ == "__main__":
    print(f"MCP Agent configured for stories path: {STORIES_PATH}")
    print("To use this agent, run: adk web story_book")
