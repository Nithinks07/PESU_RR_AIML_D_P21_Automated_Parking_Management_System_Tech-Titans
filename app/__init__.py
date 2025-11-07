from flask import Flask


def create_app():
    """
    Application factory.
    """
    app = Flask(__name__)

    # --- Register Blueprints ---

    # Dashboard (Your part)
    from app.routes.dashboard import dashboard_bp
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

    # --- Add these for your teammates' routes ---

    # This assumes they are in files like app/routes/auth.py, app/routes/entry.py, etc.
    # You will need to create these files (even if empty) and add basic blueprint objects.

    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.routes.entry import entry_bp
    app.register_blueprint(entry_bp, url_prefix='/entry')

    from app.routes.exit import exit_bp
    app.register_blueprint(exit_bp, url_prefix='/exit')

    return app
