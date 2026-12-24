class Car:
    def __init__(self) -> None:
        self.seats: int = 0
        self.engine: str = ""
        self.has_gps: bool = False

    def __str__(self) -> str:
        return f"Car(seats={self.seats}, engine='{self.engine}', has_gps={self.has_gps})"


class Manual:
    def __init__(self) -> None:
        self.content: list[str] = []

    def __str__(self) -> str:
        return "--- Car Manual ---\n" + "\n".join(self.content)