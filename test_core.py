from core import build_messages, load_policy

def test_prompt():
    messages = build_messages([], 'Return window?', load_policy())
    assert '30 days' in messages[0]['content']
    assert messages[-1]['role'] == 'user'

def test_history_limit():
    assert len(build_messages([{'role':'user','content':'x'}]*20, 'q', 'policy')) == 10
