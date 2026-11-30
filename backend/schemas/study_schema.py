from marshmallow import Schema, fields

class StudyPlannerSchema(Schema):
    id = fields.Int(dump_only=True)
    input_text = fields.Str(required=True)

