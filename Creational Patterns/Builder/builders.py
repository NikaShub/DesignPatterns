from builder import Builder
from products import Car, Manual


class CarBuilder(Builder):
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._car = Car()

    def set_seats(self, number: int) -> None:
        self._car.seats = number

    def set_engine(self, engine: str) -> None:
        self._car.engine = engine

    def set_gps(self, has_gps: bool) -> None:
        self._car.has_gps = has_gps

    def get_product(self) -> Car:
        product = self._car
        self.reset()
        return product


class CarManualBuilder(Builder):
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._manual = Manual()

    def set_seats(self, number: int) -> None:
        self._manual.content.append(f"Seats: {number}")

    def set_engine(self, engine: str) -> None:
        self._manual.content.append(f"Engine: {engine}")

    def set_gps(self, has_gps: bool) -> None:
        self._manual.content.append(f"GPS installed: {has_gps}")

    def get_product(self) -> Manual:
        product = self._manual
        self.reset()
        return product