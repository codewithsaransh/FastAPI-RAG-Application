import os

# Set dummy API key for testing
os.environ["GOOGLE_API_KEY"] = "dummy-test-api-key"

import pytest
from fastapi.testclient import TestClient
import main

client = TestClient(main.app)


# Test 1: Successful API Response
def test_ask_success(monkeypatch):

    class FakeRAGChain:

        def invoke(self, question):
            return "This is a test answer"

    # Replace original RAG chain with fake chain
    monkeypatch.setattr(main, "rag_chain", FakeRAGChain())

    response = client.post(
        "/ask",
        json={"question": "What is RAG?"}
    )

    assert response.status_code == 200

    assert response.json() == {
        "status": "success 200",
        "result": "This is a test answer"
    }

# Test 2: Short Question Validation
def test_short_question():

    response = client.post(
        "/ask",
        json={"question": "A"}
    )

    assert response.status_code == 422


# Test 3: Missing Question Validation
def test_missing_question():

    response = client.post(
        "/ask",
        json={}
    )

    assert response.status_code == 422