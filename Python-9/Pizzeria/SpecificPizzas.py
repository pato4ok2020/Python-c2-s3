from .Pizza import Pizza

class PizzaPepperoni(Pizza):
    def __init__(self):
        super().__init__(
            name="Пицца пепперони", 
            dough="тонкое, эластичное", 
            sauce="томатный", 
            filling=["пепперони", "сыр моцарелла", "орегано", "маслины"], 
            price=18
        )

class PizzaBarbecue(Pizza):
    def __init__(self):
        super().__init__(
            name="Пицца барбекю", 
            dough="традиционное, пышное", 
            sauce="барбекю", 
            filling=["курица гриль", "бекон", "красный лук", "сыр чеддер"], 
            price=20
        )

class PizzaSeafood(Pizza):
    def __init__(self):
        super().__init__(
            name="Пицца дары моря", 
            dough="тонкое, хрустящее", 
            sauce="сливочно-чесночный", 
            filling=["креветки", "кальмары", "мидии", "сыр моцарелла", "петрушка"], 
            price=22
        )