"""Image Generation Tools - 使用 Gemini 生成圖片."""

import os
import base64
from datetime import datetime
from typing import Optional

# 嘗試導入 google.genai（用於圖片生成）
try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

IMAGES_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "images")


def generate_story_image(
    scene_title: str,
    image_description: str,
    style: str = "digital art, vibrant colors, children's book illustration, fantasy"
) -> dict:
    """
    使用 Gemini 生成故事插圖。
    
    Args:
        scene_title: 場景標題
        image_description: 詳細的圖片描述（用於生成圖片）
        style: 圖片風格描述
    
    Returns:
        dict: 生成結果，包含圖片路徑
    """
    os.makedirs(IMAGES_DIR, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in scene_title)
    filename = f"{timestamp}_{safe_title}.png"
    filepath = os.path.join(IMAGES_DIR, filename)
    
    # 組合完整的圖片生成提示
    full_prompt = f"{image_description}. Art style: {style}"
    
    if not GENAI_AVAILABLE:
        return {
            "status": "error",
            "message": "google-genai 套件未安裝，無法生成圖片",
            "image_prompt": full_prompt,
            "scene_title": scene_title,
        }
    
    try:
        # 初始化 Gemini 客戶端
        client = genai.Client()
        
        # 使用 imagen-3.0-generate 模型生成圖片
        response = client.models.generate_images(
            model="imagen-3.0-generate-002",
            prompt=full_prompt,
            config=types.GenerateImagesConfig(
                number_of_images=1,
                aspect_ratio="16:9",
                safety_filter_level="block_medium_and_above",
            ),
        )
        
        # 儲存圖片
        if response.generated_images:
            image_data = response.generated_images[0].image.image_bytes
            with open(filepath, "wb") as f:
                f.write(image_data)
            
            return {
                "status": "success",
                "scene_title": scene_title,
                "filepath": filepath,
                "filename": filename,
                "message": f"已成功生成場景「{scene_title}」的插圖！",
            }
        else:
            return {
                "status": "error",
                "message": "圖片生成失敗，未返回圖片",
                "image_prompt": full_prompt,
            }
            
    except Exception as e:
        # 如果 Imagen 不可用，嘗試使用 Gemini 2.0 Flash 的圖片生成
        try:
            client = genai.Client()
            
            response = client.models.generate_content(
                model="gemini-2.0-flash-exp",
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["image", "text"],
                ),
            )
            
            # 檢查回應中是否有圖片
            for part in response.candidates[0].content.parts:
                if hasattr(part, 'inline_data') and part.inline_data:
                    image_data = part.inline_data.data
                    with open(filepath, "wb") as f:
                        f.write(base64.b64decode(image_data) if isinstance(image_data, str) else image_data)
                    
                    return {
                        "status": "success",
                        "scene_title": scene_title,
                        "filepath": filepath,
                        "filename": filename,
                        "message": f"已成功生成場景「{scene_title}」的插圖！",
                    }
            
            return {
                "status": "partial",
                "message": f"無法生成圖片，但已準備提示詞",
                "image_prompt": full_prompt,
                "scene_title": scene_title,
            }
            
        except Exception as e2:
            return {
                "status": "error",
                "message": f"圖片生成失敗: {str(e2)}",
                "image_prompt": full_prompt,
                "scene_title": scene_title,
            }
