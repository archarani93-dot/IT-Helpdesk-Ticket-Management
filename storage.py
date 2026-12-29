import json
import os


class JSONStorage:
    """Loads and saves ticket records in a JSON file."""

    def __init__(self, file_path="data/tickets.json"):
        self.file_path = file_path

    def load(self):
        if not os.path.exists(self.file_path):
            folder = os.path.dirname(self.file_path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            self.save([])
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                content = file.read().strip()
                if not content:
                    return []
                data = json.loads(content)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Storage file contains invalid JSON: {error}. "
                "The file was not overwritten; please repair it or restore a backup."
            ) from error
        except PermissionError as error:
            raise PermissionError(f"Cannot read {self.file_path}: permission denied.") from error

        if not isinstance(data, list):
            raise ValueError("Storage JSON must contain a list of ticket records.")

        return data

    def save(self, tickets):
        folder = os.path.dirname(self.file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        temp_path = self.file_path + ".tmp"
        try:
            with open(temp_path, "w", encoding="utf-8") as file:
                json.dump(tickets, file, indent=4, ensure_ascii=False)
            os.replace(temp_path, self.file_path)
        except PermissionError as error:
            raise PermissionError(f"Cannot write {self.file_path}: permission denied.") from error
        finally:
            if os.path.exists(temp_path):
                try:
                    os.remove(temp_path)
                except OSError:
                    pass
