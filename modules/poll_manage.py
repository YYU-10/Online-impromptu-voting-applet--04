from flask import Blueprint, jsonify
from store import get_poll, get_all_polls
from modules.session_util import get_session_id

poll_manage_bp = Blueprint('poll_manage', __name__)


def _serialize_poll(poll):
    voter_id = get_session_id()
    return {
        'id': poll['id'],
        'title': poll['title'],
        'options': poll['options'],
        'total_votes': sum(poll['options'].values()),
        'has_voted': voter_id in poll['voters']
    }


@poll_manage_bp.route('/api/polls', methods=['GET'])
def list_polls():
    result = [_serialize_poll(p) for p in get_all_polls()]
    return jsonify(result)


@poll_manage_bp.route('/api/polls/<poll_id>', methods=['GET'])
def get_poll_detail(poll_id):
    poll = get_poll(poll_id)
    if not poll:
        return jsonify({'error': '投票不存在'}), 404
    return jsonify(_serialize_poll(poll))
