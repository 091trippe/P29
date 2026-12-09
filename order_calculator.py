"""Клас для обчислення суми замовлення."""


class OrderCalculator:
    """Обчислює суму замовлення за ціною та кількістю товару."""

    def calculate_total(self, price: float, quantity: int) -> float:
        """Повертає добуток ціни на кількість.

        Якщо ціна або кількість від'ємні, генерує ValueError.
        """
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        if quantity < 0:
            raise ValueError("Кількість не може бути від'ємною")
        return price * quantity
