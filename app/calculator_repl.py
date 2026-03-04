from colorama import Fore, Style
from app.calculator import Calculator
from app.input_validators import validate_number
from app.observers import LoggingObserver, AutoSaveObserver
from app.logger import setup_logger


def run():
    setup_logger()

    calculator = Calculator()

    calculator.attach(LoggingObserver())
    calculator.attach(AutoSaveObserver(calculator.history))

    print(Fore.CYAN + "Advanced Calculator Started" + Style.RESET_ALL)

    while True:
        command = input(">>> ").strip()

        if command == "exit":
            print("Goodbye.")
            break

        if command == "history":
            for c in calculator.history.records:
                print(c.operation, c.a, c.b, c.result)
            continue

        if command == "undo":
            calculator.undo()
            print("Undo complete.")
            continue

        if command == "redo":
            calculator.redo()
            print("Redo complete.")
            continue

        try:
            a = validate_number(input("Enter first number: "))
            b = validate_number(input("Enter second number: "))

            result = calculator.perform(command, a, b)

            print(Fore.GREEN + f"Result: {result}" + Style.RESET_ALL)

        except Exception as e:
            print(Fore.RED + str(e) + Style.RESET_ALL)