import uuid
import time


polls = {}


def create_poll(title, options):
    poll_id = str(uuid.uuid4())[:8]
    polls[poll_id] = {
        'id': poll_id,
        'title': title,
        'options': {opt: 0 for opt in options},
        'voters': set(),
        'created_at': time.time()
    }
    return polls[poll_id]


def get_poll(poll_id):
    return polls.get(poll_id)


def get_all_polls():
    return sorted(polls.values(), key=lambda p: p['created_at'], reverse=True)


def add_vote(poll_id, option, voter_id):
    poll = polls[poll_id]
    poll['options'][option] += 1
    poll['voters'].add(voter_id)


def has_voted(poll_id, voter_id):
    poll = polls.get(poll_id)
    if not poll:
        return False
    return voter_id in poll['voters']
