from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

# creating objects
my_money_machine = MoneyMachine()
my_coffee_maker = CoffeeMaker()
my_menu = Menu()

over = False
while not over:
    user_choice = input(f"What would you like to have? ({my_menu.get_items()}): ").lower()
    if user_choice == "report":
        my_coffee_maker.report()
        my_money_machine.report()
    elif user_choice == "off":
        over = True
    else:
        drink = my_menu.find_drink(user_choice)
        if my_coffee_maker.is_resource_sufficient(drink):
            if my_money_machine.make_payment(drink.cost):
                my_coffee_maker.make_coffee(drink)
