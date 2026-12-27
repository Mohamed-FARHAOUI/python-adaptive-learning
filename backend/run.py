import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    # Port 5001: macOS AirPlay often occupies 5000
    #app.run(debug=True, port=5001)
    app.run(debug=os.getenv("FLASK_DEBUG") == "1", port=5001)