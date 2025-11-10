from flask import Flask, request, jsonify
from models import Incident, db
from database import init_db
from schemas import IncidentCreateSchema, IncidentUpdateSchema
from marshmallow import ValidationError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///incidents.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# --- Инициализация БД ---
init_db(app)

# --- Эндпоинты ---


@app.route('/incidents', methods=['POST'])
def create_incident():
    """Создать новый инцидент"""
    try:
        # Создаём экземпляр схемы и валидируем данные
        schema = IncidentCreateSchema()
        validated_data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({'error': err.messages}), 400

    incident = Incident(
        description=validated_data['description'],
        source=validated_data['source']
    )
    db.session.add(incident)
    db.session.commit()

    return jsonify(incident.to_dict()), 201


@app.route('/incidents', methods=['GET'])
def get_incidents():
    """Получить список инцидентов с фильтром по статусу"""
    status = request.args.get('status')

    query = Incident.query
    if status:
        query = query.filter_by(status=status)

    incidents = query.all()
    return jsonify([inc.to_dict() for inc in incidents]), 200


@app.route('/incidents/<int:incident_id>', methods=['PATCH'])
def update_incident_status(incident_id):
    """Обновить статус инцидента по ID"""
    try:
        # Создаём экземпляр схемы и валидируем данные
        schema = IncidentUpdateSchema()
        validated_data = schema.load(request.get_json())
    except ValidationError as err:
        return jsonify({'error': err.messages}), 400

    incident = Incident.query.get(incident_id)
    if not incident:
        return jsonify({'error': 'Incident not found'}), 404

    incident.status = validated_data['status']
    db.session.commit()

    return jsonify(incident.to_dict()), 200


# --- Обработчик 404 ---


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)
