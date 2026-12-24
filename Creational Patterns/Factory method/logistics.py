from abc import ABC, abstractmethod
from transport import Transport


class Logistics(ABC):
    @abstractmethod
    def create_transport(self) -> Transport:
        pass

    def plan_delivery(self, cargo: str) -> None:
        transport = self.create_transport()
        transport.deliver(cargo)