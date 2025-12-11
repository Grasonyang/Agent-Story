"""
Story Book Viewer - 繪本檢視器

生成 HTML 格式的繪本，可在瀏覽器中查看。

使用方式：
    python view_story.py [故事檔案名稱]
"""

import os
import sys
import json
import base64
import webbrowser
from pathlib import Path

STORIES_DIR = os.path.join(os.path.dirname(__file__), "stories")
IMAGES_DIR = os.path.join(os.path.dirname(__file__), "images")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


def image_to_base64(image_path: str) -> str:
    """將圖片轉換為 Base64 編碼."""
    # 嘗試多種路徑格式
    paths_to_try = [
        image_path,
        os.path.normpath(image_path),
        os.path.join(IMAGES_DIR, os.path.basename(image_path)),
    ]
    
    for path in paths_to_try:
        if os.path.exists(path):
            with open(path, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
    
    return ""


def generate_html(story_data: dict, output_path: str) -> str:
    """生成 HTML 格式的繪本."""
    title = story_data.get("title", "未命名故事")
    content = story_data.get("content", "")
    illustrations = story_data.get("illustrations", [])
    
    # 將故事內容分段
    paragraphs = content.split("\n\n")
    
    # 生成圖片 HTML
    images_html = ""
    for i, img_path in enumerate(illustrations):
        base64_data = image_to_base64(img_path)
        if base64_data:
            images_html += f'''
            <div class="image-container">
                <img src="data:image/png;base64,{base64_data}" alt="場景 {i+1}">
                <div class="image-caption">場景 {i+1}</div>
            </div>
            '''
    
    # 生成段落 HTML
    content_html = ""
    for para in paragraphs:
        if para.strip():
            content_html += f"<p>{para.strip()}</p>\n"
    
    html = f'''<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Noto Sans TC', 'Microsoft JhengHei', sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            min-height: 100vh;
            color: #e8e8e8;
        }}
        
        .container {{
            max-width: 1000px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        
        header {{
            text-align: center;
            margin-bottom: 60px;
        }}
        
        h1 {{
            font-size: 3rem;
            background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #ff9ff3);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 20px;
            text-shadow: 0 0 30px rgba(255, 107, 107, 0.3);
        }}
        
        .subtitle {{
            color: #888;
            font-size: 1.2rem;
        }}
        
        .gallery {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 30px;
            margin-bottom: 60px;
        }}
        
        .image-container {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .image-container:hover {{
            transform: translateY(-10px);
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4);
        }}
        
        .image-container img {{
            width: 100%;
            height: 300px;
            object-fit: cover;
        }}
        
        .image-caption {{
            padding: 15px;
            text-align: center;
            font-weight: bold;
            color: #feca57;
        }}
        
        .story-content {{
            background: rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            padding: 40px;
            backdrop-filter: blur(10px);
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
        }}
        
        .story-content h2 {{
            font-size: 1.8rem;
            color: #48dbfb;
            margin-bottom: 30px;
            border-bottom: 2px solid rgba(72, 219, 251, 0.3);
            padding-bottom: 15px;
        }}
        
        .story-content p {{
            font-size: 1.15rem;
            line-height: 2;
            margin-bottom: 20px;
            text-indent: 2em;
            color: #d0d0d0;
        }}
        
        footer {{
            text-align: center;
            margin-top: 60px;
            color: #666;
            font-size: 0.9rem;
        }}
        
        @media (max-width: 768px) {{
            .gallery {{
                grid-template-columns: 1fr;
            }}
            
            h1 {{
                font-size: 2rem;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📚 {title}</h1>
            <p class="subtitle">由 AI 創作的互動繪本</p>
        </header>
        
        <section class="gallery">
            {images_html}
        </section>
        
        <section class="story-content">
            <h2>📖 故事內容</h2>
            {content_html}
        </section>
        
        <footer>
            <p>✨ 使用 Google ADK + Gemini 創作</p>
        </footer>
    </div>
</body>
</html>
'''
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
    
    return output_path


def list_stories():
    """列出所有故事."""
    if not os.path.exists(STORIES_DIR):
        print("沒有找到任何故事。")
        return []
    
    stories = []
    for filename in sorted(os.listdir(STORIES_DIR), reverse=True):
        if filename.endswith(".json"):
            stories.append(filename)
    
    return stories


def main():
    """主程式."""
    print("\n📚 Story Book Viewer - 繪本檢視器\n")
    print("=" * 50)
    
    # 列出所有故事
    stories = list_stories()
    
    if not stories:
        print("沒有找到任何故事。請先使用 test_agent.py 創作故事。")
        return
    
    print("\n可用的故事：\n")
    for i, story in enumerate(stories, 1):
        print(f"  {i}. {story}")
    
    # 選擇故事
    if len(sys.argv) > 1:
        choice = sys.argv[1]
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(stories):
                story_file = stories[idx]
            else:
                story_file = choice
        else:
            story_file = choice
    else:
        print(f"\n輸入數字 (1-{len(stories)}) 或按 Enter 選擇最新的故事: ", end="")
        choice = input().strip()
        
        if not choice:
            story_file = stories[0]
        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(stories):
                story_file = stories[idx]
            else:
                print("無效的選擇。")
                return
        else:
            story_file = choice
    
    # 讀取故事
    story_path = os.path.join(STORIES_DIR, story_file)
    if not os.path.exists(story_path):
        print(f"找不到故事檔案: {story_file}")
        return
    
    with open(story_path, "r", encoding="utf-8") as f:
        story_data = json.load(f)
    
    print(f"\n📖 正在生成繪本: {story_data.get('title', '未命名')}...")
    
    # 生成 HTML
    output_filename = story_file.replace(".json", ".html")
    output_path = os.path.join(OUTPUT_DIR, output_filename)
    
    generate_html(story_data, output_path)
    
    print(f"\n✅ 繪本已生成: {output_path}")
    print("\n🌐 正在開啟瀏覽器...")
    
    # 開啟瀏覽器
    webbrowser.open(f"file://{os.path.abspath(output_path)}")


if __name__ == "__main__":
    main()
