from datetime import datetime
from models import Ticket, current_timestamp
from validators import PRIORITIES, STATUSES, CATEGORIES


class TicketManager:
    """Contains business operations for helpdesk tickets."""

    def __init__(self, storage):
        self.storage = storage
        self.tickets = []
        self.load_tickets()

    def load_tickets(self):
        records = self.storage.load()
        loaded = []
        seen_ids = set()
        for record in records:
            ticket = Ticket.from_dict(record)
            if not ticket.ticket_id:
                raise ValueError("A stored ticket is missing its ticket_id.")
            if ticket.ticket_id in seen_ids:
                raise ValueError(f"Duplicate ticket ID found in JSON: {ticket.ticket_id}")
            seen_ids.add(ticket.ticket_id)
            loaded.append(ticket)
        self.tickets = loaded

    def _save(self):
        self.storage.save([ticket.to_dict() for ticket in self.tickets])

    def _generate_id(self):
        numbers = []
        for ticket in self.tickets:
            ticket_id = ticket.ticket_id or ""
            if ticket_id.startswith("TKT-"):
                suffix = ticket_id[4:]
                if suffix.isdigit():
                    numbers.append(int(suffix))
        next_number = max(numbers, default=1000) + 1
        candidate = f"TKT-{next_number}"
        existing = {ticket.ticket_id for ticket in self.tickets}
        while candidate in existing:
            next_number += 1
            candidate = f"TKT-{next_number}"
        return candidate

    def create_ticket(self, requester_name, requester_email, category,
                      description, priority="Medium", assigned_to=""):
        ticket = Ticket(
            requester_name=requester_name,
            requester_email=requester_email,
            category=category,
            description=description,
            priority=priority,
            assigned_to=assigned_to,
            ticket_id=self._generate_id(),
        )
        self.tickets.append(ticket)
        try:
            self._save()
        except (OSError, PermissionError):
            self.tickets.pop()
            raise
        return ticket

    def get_all(self):
        return list(self.tickets)

    def find_by_id(self, ticket_id):
        ticket_id = ticket_id.strip().casefold()
        for ticket in self.tickets:
            if (ticket.ticket_id or "").casefold() == ticket_id:
                return ticket
        return None

    def search(self, query):
        query = query.strip().casefold()
        if not query:
            return []
        return [
            ticket for ticket in self.tickets
            if query in (ticket.ticket_id or "").casefold()
            or query in ticket.requester_name.casefold()
            or query in ticket.requester_email.casefold()
        ]

    def filter_tickets(self, field, value):
        allowed_fields = {
            "status": STATUSES,
            "priority": PRIORITIES,
            "category": CATEGORIES,
        }
        if field not in allowed_fields:
            raise ValueError("Filter field must be status, priority or category.")
        normalized = next(
            (item for item in allowed_fields[field]
             if item.casefold() == value.strip().casefold()),
            None
        )
        if normalized is None:
            raise ValueError(f"Invalid {field}. Choose: {', '.join(allowed_fields[field])}")
        return [ticket for ticket in self.tickets if getattr(ticket, field) == normalized]

    def update_ticket(self, ticket_id, **changes):
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return None

        allowed = {"priority", "status", "description", "assigned_to"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValueError(f"Fields cannot be updated: {', '.join(sorted(unknown))}")

        old_values = {key: getattr(ticket, key) for key in changes}
        old_updated_at = ticket.updated_at

        try:
            for field, value in changes.items():
                if field == "priority":
                    from validators import validate_choice
                    value = validate_choice(value, PRIORITIES, "priority")
                elif field == "status":
                    from validators import validate_choice
                    value = validate_choice(value, STATUSES, "status")
                elif field == "description":
                    from validators import validate_required
                    value = validate_required(value, "Description")
                elif field == "assigned_to":
                    value = str(value).strip()
                setattr(ticket, field, value)

            ticket.updated_at = current_timestamp()
            self._save()
        except Exception:
            for field, value in old_values.items():
                setattr(ticket, field, value)
            ticket.updated_at = old_updated_at
            raise
        return ticket

    def resolve_ticket(self, ticket_id):
        return self.update_ticket(ticket_id, status="Resolved")

    def delete_ticket(self, ticket_id):
        ticket = self.find_by_id(ticket_id)
        if ticket is None:
            return None
        index = self.tickets.index(ticket)
        self.tickets.pop(index)
        try:
            self._save()
        except Exception:
            self.tickets.insert(index, ticket)
            raise
        return ticket

    def summary(self):
        result = {
            "total": len(self.tickets),
            "by_status": {status: 0 for status in STATUSES},
            "by_priority": {priority: 0 for priority in PRIORITIES},
        }
        for ticket in self.tickets:
            result["by_status"][ticket.status] += 1
            result["by_priority"][ticket.priority] += 1
        return result
