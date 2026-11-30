from flask import Flask
from flask_smorest import Api
from .resources.study_planner import blp as StudyBlueprint

app = Flask(__name__)

app.config["API_TITLE"] = "Study Planner REST API"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"
app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = \
    "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

api = Api(app)
api.register_blueprint(StudyBlueprint)
