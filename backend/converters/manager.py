from .image import convert_image
from .document import convert_document
# from .spreadsheet import convert_spreadsheet
# from .presentation import convert_presentation
# from .audio import convert_audio
# from .video import convert_video

import os

CMD_MAPPING = {
    "Image": convert_image,
    "Document": convert_document,
    # "Spreadsheet": convert_spreadsheet,
    # "Presentation": convert_presentation,
    # "Audio": convert_audio,
    # "Video": convert_video
}

from utils.detect_type import detect_file_type

async def convert_file_task(input_path: str, output_path: str, target_format: str) -> str:
    """
    Dispatches conversion to appropriate module.
    Returns path to output file.
    """
    filename = os.path.basename(input_path)
    # Rerun detection to be safe or pass from caller.
    # For now, simplistic detection again or rely on caller?
    # Caller didn't pass category. Let's detect.
    category, _ = detect_file_type(filename)
    
    converter = CMD_MAPPING.get(category)
    if not converter:
        raise ValueError(f"No converter found for category {category}")
        
    return await converter(input_path, output_path, target_format)
