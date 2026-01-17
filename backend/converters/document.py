import os

async def convert_document(input_path: str, output_path: str, target_format: str) -> str:
    """
    Converts documents.
    """
    target = target_format.lower()
    try:
        # Try importing specific libraries based on need
        if target in ['jpg', 'png', 'jpeg']:
            import fitz  # PyMuPDF
        else:
            from pdf2docx import Converter
            from docx2pdf import convert as convert_docx_to_pdf
    except ImportError as e:
        import sys
        debug_info = f" Py: {sys.executable} Path: {sys.path}"
        raise RuntimeError(f"Required library not found for this conversion: {e} | {debug_info}")

    ext = os.path.splitext(input_path)[1].lower().replace('.', '')
    
    try:
        if ext == 'pdf' and target in ['jpg', 'png', 'jpeg']:   
            doc = fitz.open(input_path)
            output_files = []
            # Convention: if multiple pages, we might zip them or just return first page for v1?
            # PRD for v1 didn't specify multi-page handling strictly, but iLovePDF does all pages.
            # Local file converter: let's save first page or all?
            # Simplicity: Save first page as preview or single file. 
            # Better: If single page PDF, save as image. If multi, save 1st page (v1 limitation or zip).
            # Let's do first page for now to ensure it works.
            
            page = doc.load_page(0)
            pix = page.get_pixmap()
            pix.save(output_path)
            return output_path

        if ext == 'pdf' and target == 'docx':
            cv = Converter(input_path)
            cv.convert(output_path, start=0, end=None)
            cv.close()
            return output_path
            
        if ext == 'docx' and target == 'pdf':
            # docx2pdf requires MS Word on Windows.
            # If not available, this will fail.
            convert_docx_to_pdf(input_path, output_path)
            return output_path

        # Start adding basic txt support
        if target == 'txt':
             # Simplistic extraction
             pass
             
        raise NotImplementedError(f"Conversion from {ext} to {target} not yet implemented or supported locally without specific tools.")
        
    except Exception as e:
        raise RuntimeError(f"Document conversion failed: {e}")
