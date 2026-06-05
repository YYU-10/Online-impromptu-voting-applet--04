from flask import Blueprint, jsonify
from store import get_poll

poll_results_bp = Blueprint('poll_results', __name__)


@poll_results_bp.route('/api/polls/<poll_id>/results', methods=['GET'])
def get_results(poll_id):
    poll = get_poll(poll_id)
    if not poll:
        return jsonify({'error': '投票不存在'}), 404

    total = sum(poll['options'].values())
    results = {}
    for opt, count in poll['options'].items():
        results[opt] = {
            'count': count,
            'percentage': round(count / total * 100, 1) if total > 0 else 0
        }

    return jsonify({
        'title': poll['title'],
        'results': results,
        'total_votes': total
    })
