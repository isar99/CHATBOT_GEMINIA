from flask.views import MethodView
from flask_smorest import Blueprint
from ..schemas.study_schema import StudyPlannerSchema
from langchain_gemini_model.model import model_response

blp = Blueprint("StudyPlanner", "study_planner",
                description="Operations on Study Planner Activity")

@blp.route("/study-plans")
class StudyPlanner(MethodView):
    @blp.arguments(StudyPlannerSchema)
    def post(self, input_data):
        model_output_content = model_response(input_data["input_text"])
        return model_output_content

