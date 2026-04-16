import string
from password.new_password import generate_password

def test_password_characters():
    """Тест, что при генерации используются только допустимые символы"""
    valid_characters = string.ascii_letters + string.digits + string.punctuation
    password = generate_password(100)  # Генерируем длинный пароль для более надежной проверки
    for char in password:
        assert char in valid_characters

def test_heck_length():
    password = generate_password(300)
    print("ТАКОГО НЕБЫВАЕТ!!!")
    assert len(password) == 300
    
"""
Допиши еще один тест из предложенных. Или придумай свой.
Если сможешь написать больше, то будет круто!
        
def test_password_length():
    """Тест, что длина пароля соответствует заданной"""
    password = generate_password(12)
    assert len(password) == 12


def test_two_passwords_are_different():
    """Тест, что два сгенерированных подряд пароля различаются"""
    password1 = generate_password(12)
    password2 = generate_password(12)
    assert password1 != password2
    