from abc import ABC, abstractmethod

class Question(ABC):
    @abstractmethod
    def print(self):
        pass

    @abstractmethod
    def check(self, answer:str ):
        pass

class YesNoQuestion(Question):

    def __init__(self, question, answer):
        self.question = question
        self.answer = answer

    def print(self):
        print(f"[?] {self.question} (yes/no)")

    def check(self, answer:str):
         return (answer.lower() == "yes" and self.answer) or (answer.lower() == "no" and not self.answer)

class OpenQuestion(Question):

    def __init__(self, question:str, answers:list[str]):
        self.question = question
        self.answers = answers

    def print(self):
        print(f"[?] {self.question}")

    def check(self, answer:str):
        return answer in self.answers

class MultiOptionsQuestion(Question):
    def __init__(self, question: str, options:list[str], answer_index:int):
        self.question = question
        self.options = options
        self.answer_index = answer_index

    def print(self):
        print(f"[?] {self.question}\n")
        for i in range(len(self.options)):
            print(f"[{i+1}] {self.options[i]}")


    def check(self, answer):
        return int(answer) == self.answer_index + 1

class Quiz:
    def __init__(self, questions:list):
        self.questions = questions

    def start(self):
        results = []
        for i, question in enumerate(self.questions):
            if not(i == 0):
                print("\n")
            question.print()
            answer = input("\n[+] ").strip()
            results.append(question.check(answer))
        self.print_results(results)

    def print_results(self, results):
        correct_answers = sum(results)
        total_questions = len(results)
        print(f"\n\nYour score is {correct_answers}/{total_questions}\n")
        for i, result in enumerate(results, start=1):
            status = "Pass" if result else "Fail"
            print(f"[{i}] {status}")
