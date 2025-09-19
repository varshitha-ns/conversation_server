# Initializes the app package

import os

def create_app():
    from flask import Flask
    
    # Get the absolute path to the templates directory
    template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
    
    app = Flask(__name__, 
               instance_relative_config=True,
               template_folder=template_dir)
    
    app.config.from_mapping(
        SECRET_KEY='dev',  # Change this in production
    )

    # Register the blueprint
    from . import routes
    app.register_blueprint(routes.bp)

    return app
