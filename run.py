from app import create_app
from config import get_tls_context

app = create_app()

if __name__ == "__main__":
    ssl_context = get_tls_context()
    if ssl_context:
        print("🔒 Running with HTTPS enabled...")
        app.run(ssl_context=ssl_context)
    else:
        app.run(debug=True)
