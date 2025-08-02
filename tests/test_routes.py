import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()

def test_home(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"User Management System" in res.data

def test_create_user(client):
    response = client.post('/users', json={
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "testpass123"
    })
    assert response.status_code == 201
    assert b"User created successfully" in response.data

def test_login_success(client):
    client.post('/users', json={
        "name": "Login User",
        "email": "login@example.com",
        "password": "mypassword"
    })
    res = client.post('/login', json={
        "email": "login@example.com",
        "password": "mypassword"
    })
    assert res.status_code == 200
    assert res.json['status'] == 'success'
