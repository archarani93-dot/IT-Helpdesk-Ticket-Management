from datetime import datetime
from validators import (
    CATEGORIES, PRIORITIES, STATUSES,
    validate_required, validate_email, validate_choice
)


def current_timestamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")


class Ticket:
    """Represents one IT helpdesk ticket."""

    def __init__(
        self, requester_name, requester_email, category, description,
        priority="Medium", assigned_to="", ticket_id=None,
        status="Open", created_at=None, updated_at=None
    ):
        self.ticket_id = ticket_id
        self.requester_name = validate_required(requester_name, "Requester name")
        self.requester_email = validate_email(requester_email)
        self.category = validate_choice(category, CATEGORIES, "category")
        self.description = validate_required(description, "Description")
        self.priority = validate_choice(priority, PRIORITIES, "priority")
        self.status = validate_choice(status, STATUSES, "status")
        self.assigned_to = str(assigned_to).strip()
        self.created_at = created_at or current_timestamp()
        self.updated_at = updated_at or self.created_at

    def to_dict(self):
        return {
            "ticket_id": self.ticket_id,
            "requester_name": self.requester_name,
            "requester_email": self.requester_email,
            "category": self.category,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @classmethod
    def from_dict(cls, data):
        required = [
            "requester_name", "requester_email", "category",
            "description", "priority", "status"
        ]
        missing = [field for field in required if field not in data]
        if missing:
            raise ValueError(f"Ticket record missing fields: {', '.join(missing)}")

        return cls(
            requester_name=data["requester_name"],
            requester_email=data["requester_email"],
            category=data["category"],
            description=data["description"],
            priority=data["priority"],
            assigned_to=data.get("assigned_to", ""),
            ticket_id=data.get("ticket_id"),
            status=data["status"],
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
