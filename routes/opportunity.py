from flask import Blueprint, request, jsonify
from models import db, Opportunity

# ✅ DEFINE BLUEPRINT FIRST
opp_bp = Blueprint('opp', __name__)

# -------------------------------
# ADD OPPORTUNITY
# -------------------------------
@opp_bp.route('/add', methods=['POST'])
def add_opportunity():
    data = request.json

    opp = Opportunity(
        title=data['title'],
        category=data['category'],
        duration=data['duration'],
        start_date=data['start_date'],
        description=data['description'],
        skills=data['skills'],
        future_opportunities=data['future_opportunities'],
        max_applicants=data.get('max_applicants'),
        admin_id=data['admin_id']
    )

    db.session.add(opp)
    db.session.commit()

    return jsonify({"message": "Opportunity added"})


# -------------------------------
# VIEW ALL
# -------------------------------
@opp_bp.route('/all/<int:admin_id>', methods=['GET'])
def get_all(admin_id):
    data = Opportunity.query.filter_by(admin_id=admin_id).all()

    result = []
    for o in data:
        result.append({
            "id": o.id,
            "title": o.title,
            "category": o.category,
            "duration": o.duration,
            "start_date": o.start_date,
            "description": o.description
        })

    return jsonify(result)


# -------------------------------
# UPDATE
# -------------------------------
@opp_bp.route('/update/<int:id>', methods=['PUT'])
def update_opportunity(id):
    data = request.json
    opp = Opportunity.query.get(id)

    if not opp:
        return jsonify({"error": "Not found"}), 404

    opp.title = data.get('title', opp.title)
    db.session.commit()

    return jsonify({"message": "Updated successfully"})


# -------------------------------
# DELETE
# -------------------------------
@opp_bp.route('/delete/<int:id>', methods=['DELETE'])
def delete_opportunity(id):
    opp = Opportunity.query.get(id)

    if not opp:
        return jsonify({"error": "Not found"}), 404

    db.session.delete(opp)
    db.session.commit()

    return jsonify({"message": "Deleted successfully"})

@opp_bp.route('/<int:id>', methods=['GET'])
def get_one_opportunity(id):
    opp = Opportunity.query.get(id)

    if not opp:
        return jsonify({"error": "Not found"}), 404

    return jsonify({
        "id": opp.id,
        "title": opp.title,
        "category": opp.category,
        "duration": opp.duration,
        "start_date": opp.start_date,
        "description": opp.description,
        "skills": opp.skills,
        "future_opportunities": opp.future_opportunities,
        "max_applicants": opp.max_applicants
    })