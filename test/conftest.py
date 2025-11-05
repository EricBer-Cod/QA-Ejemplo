import pytest



@pytest.fixture
def numeros():
    return 5,5

@pytest.fixture
def usuario_correcto():
    return {"nombre": "bray", "password": "123456"}
