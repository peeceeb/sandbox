from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send_message(self, message):
        pass

    @abstractmethod
    def delivery_status(self):
        pass

    def notification_info(self):
        print("Notification service active")


class EmailNotification(Notification):
    def __init__(self, recipient="user@example.com"):
        self.recipient = recipient
        self._status = "Pending"

    def send_message(self, message):
        print(f"Sending email to {self.recipient}: {message}")
        self._status = "Delivered via Email"

    def delivery_status(self):
        return self._status


class SMSNotification(Notification):
    def __init__(self, phone_number="+1-555-0100"):
        self.phone_number = phone_number
        self._status = "Pending"

    def send_message(self, message):
        print(f"Sending SMS to {self.phone_number}: {message}")
        self._status = "Delivered via SMS"

    def delivery_status(self):
        return self._status


if __name__ == "__main__":
    notifications = [
        EmailNotification("alice@example.com"),
        SMSNotification("+91-9876543210"),
    ]

    for service in notifications:
        service.notification_info()
        service.send_message("Your verification code is 482910.")
        print(f"Status: {service.delivery_status()}\n")