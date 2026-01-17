import sys
print(f"Python version: {sys.version}")
try:
    import fitz
    print("SUCCESS: fitz imported")
    print(fitz.__file__)
except ImportError as e:
    print(f"FAILURE: {e}")
except Exception as e:
    print(f"ERROR: {e}")
