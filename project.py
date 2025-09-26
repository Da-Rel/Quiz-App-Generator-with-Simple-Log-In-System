import pyfiglet
from quiz import YesNoQuestion, OpenQuestion, MultiOptionsQuestion, Quiz
from login_system import LoginSystem

log = LoginSystem()
def main():
    #Welcome
    print(pyfiglet.figlet_format("Welcome", font="slant") + "Quiz App Generator with Simple Login System")
    #Register User
    print('Register User')
    register_user = input('Username: ')
    register_pass = input('Password: ')
    print(register_User(register_user, register_pass))

    #Login User
    print('\nLogin User')
    login_user = input('Username: ')
    login_pass = input('Password: ')
    print(login_User(login_user, login_pass))

    #StartQuiz()
    StartQuiz()

    #SignOUT
    print(pyfiglet.figlet_format("Thank You", font="slant") + "For using Quiz App Generator")
    log.sign_out(login_user)


def login_User(username, password):
    return log.login(username, password)

def register_User(username, password):
    return log.register(username, password)

def StartQuiz():
    questions = [
    YesNoQuestion("Is Python considered an interpreted language?", True),
    YesNoQuestion("Can a Python variable change its data type after being assigned?", True),
    YesNoQuestion("Does the '==' operator check for value equality in Python?", True),
    YesNoQuestion("Can an 'if' statement be used without an 'else' block?", True),
    YesNoQuestion("Can a Python function return multiple values?", True),

    OpenQuestion("What keyword is used to define a class in Python?", ["class"]),
    OpenQuestion("Which principle of OOP restricts direct access to some object attributes?", ["encapsulation"]),
    OpenQuestion("What is it called when a class inherits properties and behaviors from another class?", ["inheritance"]),
    OpenQuestion("Which OOP principle hides implementation details and only exposes necessary features?", ["abstraction"]),
    OpenQuestion("What is an instance of a class commonly called?", ["object"]),

    MultiOptionsQuestion(
        "Which keyword is used in Python for exception handling?",
        ["try", "catch", "except", "throw"],
        2  # "except"
    ),
    MultiOptionsQuestion(
        "Which mode is used to open a file for writing in Python?",
        ["r", "w", "a", "x"],
        1  # "w"
    ),
    MultiOptionsQuestion(
        "Which module provides support for regular expressions in Python?",
        ["regex", "pyregex", "re", "match"],
        2  # "re"
    ),
    MultiOptionsQuestion(
        "What command is used to create a new virtual environment in Python 3?",
        ["pip create venv", "python3 -m venv env", "virtualenv create", "py -env"],
        1  # "python3 -m venv env"
    ),
    MultiOptionsQuestion(
        "Which keyword is used to handle code that should always run, even if an error occurs?",
        ["finally", "end", "ensure", "close"],
        0  # "finally"
    ),
]

    quiz = Quiz(questions)
    quiz.start()


if __name__ == "__main__":
    main()
