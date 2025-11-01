import pytest
"""
# sistema de login
# usuarios
# password
# credenciales= correctas
def login(usuario, password, usuario_correcto):
    return usuario == usuario_correcto["nombre"] and password == usuario_correcto["password"]

@pytest.mark.parametrize(
    "usuario, password, esperado", [
        ("peppito","123", False),
        ("bray","123456", True),
        ("","123", False)
    ]
)
def test_login(usuario, password, esperado, usuario_correcto):
    resultado = login(usuario, password, usuario_correcto)
    assert resultado == esperado
"""
# sistema de envio de emails
# destinatario      bray@gmail.com

def enviar_email(destinatario):
    if '@' not in destinatario:
        return False
    return True

@pytest.fixture
def email_send():
    return enviar_email

# casos de prueba
@pytest.mark.parametrize(
    "correo, esperado", [
        ("usuario@gmail.com", True),
        ("empresa@empresa.com", True),
        ("correo_invalido", False)
    ]
)
def test_envio_de_email(correo, esperado, email_send):
    resultado  = email_send(correo)
    assert resultado == esperado