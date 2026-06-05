from flask import Blueprint, request, jsonify
from store import create_poll

poll_create_bp = Blueprint('poll_create', __name__)


@poll_create_bp.route('/api/polls', methods=['POST'])
def create():
    data = request.get_json()
    title = data.get('title', '').strip()
    options = data.get('options', [])

    if not title:
        return jsonify({'error': '投票主题不能为空'}), 400
    if len(options) < 2:
        return jsonify({'error': '至少需要两个选项'}), 400

    options = [o.strip() for o in options if o.strip()]
    if len(options) < 2:
        return jsonify({'error': '有效选项至少需要两个'}), 400

    poll = create_poll(title, options)
    return jsonify({
        'id': poll['id'],
        'title': poll['title'],
        'options': list(poll['options'].keys())
    }), 201
