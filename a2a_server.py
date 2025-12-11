"""
A2A Server - 透過 Agent-to-Agent 協議暴露 Story Book 代理

此範例展示如何透過 A2A 協議讓其他代理系統存取 Story Book 代理。

使用方式：
    python a2a_server.py

這將在 http://localhost:8080 啟動 A2A 伺服器。
Agent Card 可在 http://localhost:8080/.well-known/agent.json 存取。
"""

import os
import sys

# 確保可以找到 story_book 模組
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

from google.adk.a2a import A2aServer
from story_book.agent import root_agent


def main():
    """啟動 A2A 伺服器."""
    host = os.getenv("A2A_HOST", "0.0.0.0")
    port = int(os.getenv("A2A_PORT", "8080"))

    print("=" * 60)
    print("Story Book A2A Server")
    print("=" * 60)
    print(f"Starting server on {host}:{port}")
    print(f"Agent Card: http://localhost:{port}/.well-known/agent.json")
    print("=" * 60)

    # 創建 A2A 伺服器
    a2a_server = A2aServer(
        agent=root_agent,
        host=host,
        port=port,
    )

    # 啟動伺服器
    a2a_server.run()


if __name__ == "__main__":
    main()
