import pytest
from main import check_access

def test_minor():
    assert check_access(17) == "Доступ ограничен"

def test_boundary():
    assert check_access(18) == "Доступ разрешён"

def test_adult():
    assert check_access(30) == "Доступ разрешён"

def test_negative():
    with pytest.raises(ValueError):
        check_access(-5)

def test_float():
    with pytest.raises(TypeError):
        check_access(20.5)