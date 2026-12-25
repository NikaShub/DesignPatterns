from event_manager import EventManager


class Editor:
    def __init__(self) -> None:
        self.events = EventManager("open", "save")
        self._filename: str | None = None

    def open_file(self, filename: str) -> None:
        self._filename = filename
        self.events.notify("open", filename)

    def save_file(self) -> None:
        if self._filename:
            self.events.notify("save", self._filename)