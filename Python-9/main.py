import Pizzeria

menu = [Pizzeria.PizzaBarbecue(), Pizzeria.PizzaPepperoni(), Pizzeria.PizzaSeafood()]
terminal = Pizzeria.Terminal(menu)

while True:
    try:
        terminal.display_commands()
        command = int(input("Введите номер команды: "))
        terminal.process_command(command)
    except ValueError as ex:
        print("Неверное значение!")
        print(ex)