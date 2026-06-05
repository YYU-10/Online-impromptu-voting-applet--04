from modules.poll_create import poll_create_bp
from modules.poll_manage import poll_manage_bp
from modules.poll_vote import poll_vote_bp
from modules.poll_results import poll_results_bp


def register_blueprints(app):
    app.register_blueprint(poll_create_bp)
    app.register_blueprint(poll_manage_bp)
    app.register_blueprint(poll_vote_bp)
    app.register_blueprint(poll_results_bp)
