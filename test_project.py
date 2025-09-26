from project import main, register_User, login_User, StartQuiz
import builtins

def test_StartQuiz(monkeypatch):
    fake_inputs = iter([
        "yes", "yes", "yes", "yes", "yes",
        "class", "encapsulation", "inheritance", "abstraction", "object",
        "3", "2", "3", "2", "1"
    ])
    monkeypatch.setattr(builtins, "input", lambda _: next(fake_inputs))
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: None)
    StartQuiz()

def test_login_User():
    register_User('darel1', 'pass')
    assert login_User('darel1', 'passewq') == 'password doesn\'t match'
    assert login_User('darel', 'pass') == 'user isn\'t in the system'
    assert login_User('darel1', 'pass') == 'user logged in successfully'

    register_User('darel12', 'pass12')
    assert login_User('darel12', 'passdsa') == 'password doesn\'t match'
    assert login_User('darel', 'pass12') == 'user isn\'t in the system'
    assert login_User('darel12', 'pass12') == 'user logged in successfully'

def test_register_User():
    assert register_User("user1", "pass1") == 'user registered successfully'
    assert register_User("user12", "pass12") == 'user registered successfully'
    assert register_User("user123", "pass123") == 'user registered successfully'
    assert register_User("user1234", "pass1234") == 'user registered successfully'

    assert register_User("user1", "password1") == 'user already exists'
    assert register_User("user12", "password12") == 'user already exists'

if __name__ == "__main__":
    main()
