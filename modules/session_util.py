import uuid
from flask import session


def get_session_id():
    if 'voter_id' not in session:
        session['voter_id'] = str(uuid.uuid4())
    return session['voter_id']
