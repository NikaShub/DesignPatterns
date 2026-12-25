from listener import EventListener


class LoggingListener(EventListener):
    def update(self, event_type: str, filename: str) -> None:
        print(f"[LOG]: {event_type} operation performed on '{filename}'")


class EmailAlertsListener(EventListener):
    def __init__(self, email: str) -> None:
        self.email = email

    def update(self, event_type: str, filename: str) -> None:
        print(f"[EMAIL to {self.email}]: Someone performed '{event_type}' on '{filename}'")