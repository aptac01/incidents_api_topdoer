from marshmallow import Schema, fields, validate


class IncidentCreateSchema(Schema):
    description = fields.Str(required=True, validate=validate.Length(min=1, max=500))
    source = fields.Str(required=True, validate=validate.Length(max=50))


class IncidentUpdateSchema(Schema):
    status = fields.Str(
        required=True,
        validate=validate.OneOf(['open', 'in_progress', 'resolved', 'closed'])
    )
