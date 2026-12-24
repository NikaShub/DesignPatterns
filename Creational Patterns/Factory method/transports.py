from transport import Transport


class Truck(Transport):
    def deliver(self, cargo: str) -> None:
        print(f"Delivering '{cargo}' by land in a box truck.")


class Ship(Transport):
    def deliver(self, cargo: str) -> None:
        print(f"Delivering '{cargo}' by sea in a container ship.")


class Plane(Transport):
    def deliver(self, cargo: str) -> None:
        print(f"Delivering '{cargo}' by air in a cargo plane.")