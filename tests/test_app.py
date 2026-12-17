import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):
    return create_app(str(tmp_path/'test.db')).test_client()

def test_health(client):
    assert client.get('/health').json == {'status':'ok'}

def test_home(client):
    assert client.get('/').status_code == 200

def test_publish_search_detail(client):
    assert client.post('/add',data={'title':'Pizza','ingredients':'Tomate','instructions':'Cuire'}).status_code == 302
    assert b'Pizza' in client.get('/?q=Pizza').data
    assert b'Pizza' not in client.get('/?q=Soupe').data
    assert b'Tomate' in client.get('/recipe/1').data

def test_invalid(client):
    assert client.post('/add',data={'title':''}).status_code == 400

def test_missing(client):
    assert client.get('/recipe/999').status_code == 404
def test_echec_volontaire():
    assert 1 == 2