"""Story Book Tools - 故事儲存和載入工具."""

import os
import json
from datetime import datetime
from typing import Optional

STORIES_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "stories")


def save_story(
    title: str, content: str, illustrations: Optional[list[str]] = None
) -> dict:
    """
    儲存故事到檔案系統。

    Args:
        title: 故事標題
        content: 故事內容
        illustrations: 插圖描述列表（可選）

    Returns:
        dict: 儲存結果，包含檔案路徑和狀態訊息
    """
    os.makedirs(STORIES_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in title)
    filename = f"{timestamp}_{safe_title}.json"
    filepath = os.path.join(STORIES_DIR, filename)

    story_data = {
        "title": title,
        "content": content,
        "illustrations": illustrations or [],
        "created_at": datetime.now().isoformat(),
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(story_data, f, ensure_ascii=False, indent=2)

    return {
        "status": "success",
        "filepath": filepath,
        "filename": filename,
        "message": f"故事「{title}」已成功儲存！",
    }


def load_story(filename: str) -> dict:
    """
    從檔案系統載入故事。

    Args:
        filename: 故事檔案名稱

    Returns:
        dict: 故事內容或錯誤訊息
    """
    filepath = os.path.join(STORIES_DIR, filename)

    if not os.path.exists(filepath):
        return {"status": "error", "message": f"找不到故事檔案: {filename}"}

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            story_data = json.load(f)
        return {"status": "success", "story": story_data}
    except json.JSONDecodeError:
        return {"status": "error", "message": f"無法解析故事檔案: {filename}"}


def list_stories() -> dict:
    """
    列出所有已儲存的故事。

    Returns:
        dict: 故事列表，包含標題、檔名和建立時間
    """
    if not os.path.exists(STORIES_DIR):
        return {"status": "success", "stories": [], "message": "目前沒有任何故事。"}

    stories = []
    for filename in sorted(os.listdir(STORIES_DIR), reverse=True):
        if filename.endswith(".json"):
            filepath = os.path.join(STORIES_DIR, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    stories.append(
                        {
                            "filename": filename,
                            "title": data.get("title", "未知標題"),
                            "created_at": data.get("created_at", "未知時間"),
                        }
                    )
            except (json.JSONDecodeError, IOError):
                continue

    return {
        "status": "success",
        "stories": stories,
        "count": len(stories),
        "message": f"共有 {len(stories)} 個故事。",
    }


def delete_story(filename: str) -> dict:
    """
    刪除指定的故事檔案。

    Args:
        filename: 故事檔案名稱

    Returns:
        dict: 刪除結果
    """
    filepath = os.path.join(STORIES_DIR, filename)

    if not os.path.exists(filepath):
        return {"status": "error", "message": f"找不到故事檔案: {filename}"}

    try:
        os.remove(filepath)
        return {"status": "success", "message": f"故事檔案 {filename} 已刪除。"}
    except OSError as e:
        return {"status": "error", "message": f"刪除失敗: {str(e)}"}
