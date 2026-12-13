from app2 import (update_messages,
                  send_and_receive, 
                  AGENT)
import pytest
from unittest.mock import patch, Mock
from requests.exceptions import ConnectionError, HTTPError, Timeout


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

    with patch("app2.requests.post", return_value = mock_response) as mock_post:
        answer = send_and_receive(messages=[])
    assert answer == "Hello!"
    mock_post.assert_called_once_with(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen3:8b",
            "messages": [],
            "keep_alive": -1,
            "stream": False
        },
        timeout=(5, 120)
    )

def test_connection_error():
    with patch("app2.requests.post", side_effect=ConnectionError):
        with pytest.raises(ConnectionError):
            send_and_receive(messages=[])
        

def test_http_error():
    mock_response = Mock()

    mock_response.raise_for_status.side_effect = HTTPError

    with patch("app2.requests.post", return_value=mock_response):
        with pytest.raises(HTTPError):
            send_and_receive(messages=[])


def test_timeout():
    with patch("app2.requests.post", side_effect=Timeout):
        with pytest.raises(Timeout):
            send_and_receive(messages=[])