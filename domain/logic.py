class Cafe:

    PRICE = {
        'Tea': 20.0,
        'Coffee': 30.0}


    def buy(self, drink: str, money: float) -> tuple[str, float]:
        self._validate_drink(drink)
        change = self._bill(drink, money)
        return drink, change

    def _bill(self, drink: str, money: float) -> float:
        change = money - self.PRICE[drink]
        if change < 0:
            raise MoneyNotEnough()
        return change

    def _validate_drink(self, drink: str):
        if drink not in self.PRICE:
            raise DrinkNotInMenu()


class DrinkNotInMenu(Exception):
    pass


class MoneyNotEnough(Exception):
    pass