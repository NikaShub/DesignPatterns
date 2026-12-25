from listener import EventListener


class EventManager:
    def __init__(self, *operations: str) -> None:
        self._listeners: dict[str, list[EventListener]] = {op: [] for op in operations}

    def subscribe(self, event_type: str, listener: EventListener) -> None:
        self._listeners[event_type].append(listener)

    def unsubscribe(self, event_type: str, listener: EventListener) -> None:
        self._listeners[event_type].remove(listener)

    def notify(self, event_type: str, filename: str) -> None:
        for listener in self._listeners[event_type]:
            listener.update(event_type, filename)