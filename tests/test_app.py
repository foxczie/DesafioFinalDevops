import pytest
import werkzeug
from flask_jwt_extended import create_access_token
from app import app

# Patch para manter compatibilidade com werkzeug em ambientes onde __version__ pode faltar
if not hasattr(werkzeug, '__version__'):
    werkzeug.__version__ = "mock-version"

@pytest.fixture()
def client():
    app.config['TESTING'] = True
    with app.app_context():
        yield app.test_client()


@pytest.fixture()
def auth_header():
    # Cria um token JWT valido para testes protegidos
    with app.app_context():
        token = create_access_token(identity="user")
    return {"Authorization": f"Bearer {token}"}

def test_items_returns_full_list(client):
    response = client.get('/items')
    data = response.get_json()
    assert response.status_code == 200
    assert data == {"items": ["item1", "item2", "item3"]}


def test_protected_with_valid_token(client, auth_header):
    response = client.post('/protected', headers=auth_header)
    data = response.get_json()
    assert response.status_code == 200
    assert data == {"message": "Protected route"}


def test_login_disallows_post(client):
    response = client.post('/login')
    assert response.status_code == 405