from . import main_bp


@main_bp.get("/api/health")
def health():
    return {"status": "success", "message": "Python Adaptive Learning API is running"}