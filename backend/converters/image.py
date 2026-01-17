from PIL import Image
import os

async def convert_image(input_path: str, output_path: str, target_format: str) -> str:
    """
    Converts images using Pillow.
    """
    try:
        # Pillow supports many formats.
        # PDF conversion from Image is also supported by Pillow (save as PDF).
        
        img = Image.open(input_path)
        
        # Handle RGB for JPEG/PDF
        if target_format.upper() in ["JPG", "JPEG", "PDF"] and img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
            
        # Pillow save expects format to be explicit or inferred from ext.
        # output_path has extension.
        
        img.save(output_path)
        return output_path
    except Exception as e:
        raise RuntimeError(f"Image conversion failed: {e}")
