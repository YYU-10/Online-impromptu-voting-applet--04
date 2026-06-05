from flask import Blueprint, request, jsonify
from store import get_poll, add_vote, has_voted
from modules.session_util import get_session_id

poll_vote_bp = Blueprint('poll_vote', __name__)


@poll_vote_bp.route('/api/polls/<poll_id>/vote', methods=['POST'])
def vote(poll_id):
    poll = get_poll(poll_id)
    if not poll:
        return jsonify({'error': '投票不存在'}), 404

    voter_id = get_session_id()
    if has_voted(poll_id, voter_id):
        return jsonify({'error': '您已经投过票了'}), 403

    data = request.get_json()
    option = data.get('option', '').strip()

    if option not in poll['options']:
        return jsonify({'error': '无效的选项'}), 400

    add_vote(poll_id, option, voter_id)

    return jsonify({
        'success': True,
        'options': poll['options'],
        'total_votes': sum(poll['options'].values())
    })
