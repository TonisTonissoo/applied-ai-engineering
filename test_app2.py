from app2 import (update_messages,
                  send_and_receive, 
                  AGENT)
from unittest.mock import patch, Mock


def test_adding_message():
    mem = []
    prompt = "Hello"
    update_messages(prompt, mem)
    assert mem == [{"role":"user", "content" : prompt}]


def test_conversation_history():
    mem = []
    prompt = "Hello"
    prompt2 = "Hello there!"

    update_messages(prompt, mem)
    update_messages(prompt2, mem, AGENT)

    correct = [{"role":"user", "content" : prompt}, 
               {"role":"assistant", "content" : prompt2}]

    assert mem == correct

def test_send_and_receive():
    mock_response = Mock()
    mock_response.json.return_value = {"message": {"content": "Hello!"}}

    with patch("app2.requests.post", return_value = mock_response):
        answer = send_and_receive(messages=[])
    assert answer == "Hello!"