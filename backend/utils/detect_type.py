import os

# Categories
CATEGORY_IMAGE = "Image"
CATEGORY_DOCUMENT = "Document"
CATEGORY_SPREADSHEET = "Spreadsheet"
CATEGORY_PRESENTATION = "Presentation"
CATEGORY_AUDIO = "Audio"
CATEGORY_VIDEO = "Video"
CATEGORY_UNKNOWN = "Unknown"

# Format Mappings
FORMATS = {
    CATEGORY_IMAGE: {
        "inputs": ["jpg", "jpeg", "png", "webp", "bmp", "tiff", "gif"],
        "outputs": ["jpg", "png", "webp", "pdf", "bmp", "tiff"] # Added specific outputs
    },
    CATEGORY_DOCUMENT: {
        "inputs": ["pdf", "docx", "doc", "txt", "rtf", "odt"],
        "outputs": ["pdf", "docx", "txt", "html", "jpg", "png"]
    },
    CATEGORY_SPREADSHEET: {
        "inputs": ["xls", "xlsx", "csv", "ods"],
        "outputs": ["xlsx", "csv", "pdf"]
    },
    CATEGORY_PRESENTATION: {
        "inputs": ["ppt", "pptx", "odp", "pdf"],
        "outputs": ["pdf", "pptx", "jpg", "png"]
    },
    # Experimental
    CATEGORY_AUDIO: {
        "inputs": ["mp3", "wav", "aac", "ogg", "flac"],
        "outputs": ["mp3", "wav", "aac"]
    },
    CATEGORY_VIDEO: {
        "inputs": ["mp4", "avi", "mov", "mkv", "webm"],
        "outputs": ["mp4", "avi", "mov", "webm", "gif"]
    }
}

class GlobalSupportedFormats:
    pass # Placeholder

def detect_file_type(filename: str):
    ext = filename.split('.')[-1].lower() if '.' in filename else ""
    
    for category, data in FORMATS.items():
        if ext in data["inputs"]:
            return category, ext.upper()
            
    return CATEGORY_UNKNOWN, ext.upper()

def get_valid_outputs(category: str, current_format: str):
    """
    Returns a list of valid output formats for a given category and current format.
    """
    if category not in FORMATS:
        return []
    
    possible_outputs = FORMATS[category]["outputs"]
    
    # Filter out current format (converting png to png is redundant usually, but sometimes useful for resizing? PRD says 'any -> any' within rules)
    # PRD doesn't explicitly ban same-format conversion, but usually we exclude it to avoid confusion unless processing happens.
    # We will include it if it's in the list.
    
    # Specific Rule Updates based on PRD:
    # Spreadsheet: PDF -> Spreadsheet NOT supported.
    if category == CATEGORY_SPREADSHEET and current_format.lower() == 'pdf':
         return [] # Or restricted list
         
    # Presentation: PDF -> PPTX not guaranteed (excluded in v1)
    if category == CATEGORY_PRESENTATION and current_format.lower() == 'pdf':
        return ["JPG", "PNG"] # PDF input to Preso category can output Images.
        
    return [fmt.upper() for fmt in possible_outputs if fmt.lower() != current_format.lower()]
