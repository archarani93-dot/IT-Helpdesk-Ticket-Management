import json
import os
import tempfile
import unittest

from storage import JSONStorage
from ticket_manager import TicketManager


class TicketManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = os.path.join(self.temp_dir.name, "tickets.json")
        self.manager = TicketManager(JSONStorage(self.file_path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def create_sample(self):
        return self.manager.create_ticket(
            "Alex Mathew", "alex@example.com", "Hardware",
            "Laptop does not start", "High"
        )

    def test_create_valid_ticket_and_save(self):
        ticket = self.create_sample()
        self.assertEqual(ticket.ticket_id, "TKT-1001")
        with open(self.file_path, encoding="utf-8") as file:
            self.assertEqual(json.load(file)[0]["ticket_id"], "TKT-1001")

    def test_blank_requester_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.create_ticket("   ", "alex@example.com", "Hardware", "Issue")

    def test_invalid_email_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.create_ticket("Alex", "not-an-email", "Hardware", "Issue")

    def test_invalid_priority_rejected(self):
        with self.assertRaises(ValueError):
            self.manager.create_ticket("Alex", "alex@example.com", "Hardware", "Issue", "UrgentX")

    def test_search_unknown_id_returns_empty(self):
        self.assertEqual(self.manager.search("TKT-9999"), [])

    def test_search_is_case_insensitive_partial(self):
        self.create_sample()
        self.assertEqual(len(self.manager.search("ALEX")), 1)
        self.assertEqual(len(self.manager.search("example.com")), 1)

    def test_update_status_and_persist(self):
        ticket = self.create_sample()
        self.manager.update_ticket(ticket.ticket_id, status="In Progress")
        reloaded = TicketManager(JSONStorage(self.file_path))
        self.assertEqual(reloaded.find_by_id(ticket.ticket_id).status, "In Progress")

    def test_delete_unknown_returns_none(self):
        self.assertIsNone(self.manager.delete_ticket("TKT-9999"))

    def test_delete_removes_ticket(self):
        ticket = self.create_sample()
        self.manager.delete_ticket(ticket.ticket_id)
        self.assertEqual(self.manager.get_all(), [])

    def test_missing_file_initialises_empty_store(self):
        path = os.path.join(self.temp_dir.name, "missing", "tickets.json")
        manager = TicketManager(JSONStorage(path))
        self.assertEqual(manager.get_all(), [])
        self.assertTrue(os.path.exists(path))

    def test_malformed_json_is_not_overwritten(self):
        with open(self.file_path, "w", encoding="utf-8") as file:
            file.write("{invalid json")
        with self.assertRaises(ValueError):
            TicketManager(JSONStorage(self.file_path))
        with open(self.file_path, encoding="utf-8") as file:
            self.assertEqual(file.read(), "{invalid json")

    def test_duplicate_id_in_storage_rejected(self):
        records = [{
            "ticket_id": "TKT-1001", "requester_name": "Alex",
            "requester_email": "alex@example.com", "category": "Hardware",
            "description": "Keyboard issue", "priority": "Low",
            "status": "Open"
        }, {
            "ticket_id": "TKT-1001", "requester_name": "Sam",
            "requester_email": "sam@example.com", "category": "Software",
            "description": "App issue", "priority": "Medium",
            "status": "Open"
        }]
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(records, file)
        with self.assertRaises(ValueError):
            TicketManager(JSONStorage(self.file_path))


if __name__ == "__main__":
    unittest.main()
