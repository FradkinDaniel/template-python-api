from flask import Flask, jsonify
import os

def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(ok=True)

    @app.get("/")
    def root():
        return jsonify(name="template-python-api", version="0.1.0")

    return app


if __name__ == "__main__":
    # Local dev runner
    from dotenv import load_dotenv

    load_dotenv()

    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    app = create_app()
    app.run(host=host, port=port)
