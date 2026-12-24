from abc import ABC, abstractmethod


class Builder(ABC):
    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def set_seats(self, number: int) -> None:
        pass

    @abstractmethod
    def set_engine(self, engine: str) -> None:
        pass

    @abstractmethod
    def set_gps(self, has_gps: bool) -> None:
        pass