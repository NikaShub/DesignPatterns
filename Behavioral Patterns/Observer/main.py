from editor import Editor
from listeners import LoggingListener, EmailAlertsListener


def main() -> None:
    editor = Editor()

    logger = LoggingListener()
    email_alerts = EmailAlertsListener("admin@example.com")

    editor.events.subscribe("open", logger)
    editor.events.subscribe("save", email_alerts)

    editor.open_file("report.txt")
    editor.save_file()

    editor.events.unsubscribe("open", logger)
    editor.open_file("notes.txt")
    editor.save_file()


if __name__ == "__main__":
    main()