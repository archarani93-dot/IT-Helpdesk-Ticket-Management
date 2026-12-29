# \# IT Helpdesk Ticket Management System

# 

# \## 1. Project Overview

# 

# The \*\*IT Helpdesk Ticket Management System\*\* is a menu-driven Python application developed to manage internal IT support requests.

# 

# It allows users to create, view, search, filter, update, resolve, and delete support tickets through a simple command-line interface.

# 

# The application uses Object-Oriented Programming (OOP) concepts and JSON file storage to maintain ticket records.

# 

# \## 2. Main Features

# 

# \- Create new support tickets.

# \- View all available tickets.

# \- Search tickets by ID, requester name, or email.

# \- Filter tickets by status, priority, and category.

# \- Update ticket details.

# \- Mark tickets as resolved.

# \- Delete tickets with confirmation.

# \- Generate ticket summaries.

# \- Automatically generate unique ticket IDs.

# \- Store ticket information in JSON format.

# \- Validate user inputs.

# \- Handle file and data errors.

# 

# \## 3. Technologies Used

# 

# \- Python 3.9+

# \- JSON

# \- Object-Oriented Programming (OOP)

# \- Visual Studio Code

# 

# No third-party Python packages are required.

# 

# \## 4. Project Structure

# 

# ```text

# it\_helpdesk/

# │

# ├── main.py

# ├── models.py

# ├── ticket\_manager.py

# ├── storage.py

# ├── validators.py

# ├── README.md

# │

# ├── data/

# │   └── tickets.json

# │

# └── tests/

# ```

# 

# \## 5. Installation and Setup

# 

# 1\. Extract the project folder.

# 2\. Open the `it\_helpdesk` folder in Visual Studio Code.

# 3\. Open the terminal.

# 4\. Run the application:

# 

# ```bash

# python main.py

# ```

# 

# Alternatively:

# 

# ```bash

# python3 main.py

# ```

# 

# or

# 

# ```bash

# py main.py

# ```

# 

# \## 6. Application Menu

# 

# The application provides the following options:

# 

# 1\. Create a New Ticket

# 2\. View All Tickets

# 3\. Search Tickets

# 4\. Filter Tickets

# 5\. Update Ticket Details

# 6\. Mark Ticket as Resolved

# 7\. Delete Ticket

# 8\. View Ticket Summary

# 9\. Exit

# 

# \## 7. Ticket Information

# 

# Each ticket contains:

# 

# \- Ticket ID

# \- Requester Name

# \- Requester Email

# \- Category

# \- Issue Description

# \- Priority

# \- Status

# \- Assigned To

# \- Created Date and Time

# \- Updated Date and Time

# 

# \## 8. Validation Rules

# 

# \*\*Requester Name:\*\* Cannot be blank.

# 

# \*\*Email:\*\* Must follow a basic valid email format.

# 

# \*\*Category:\*\*

# \- Hardware

# \- Software

# \- Network

# \- Account

# \- Other

# 

# \*\*Priority:\*\*

# \- Low

# \- Medium

# \- High

# \- Critical

# 

# \*\*Status:\*\*

# \- Open

# \- In Progress

# \- Waiting

# \- Resolved

# 

# Ticket IDs are automatically generated and checked against existing records.

# 

# \## 9. Data Storage

# 

# Ticket information is stored in:

# 

# `data/tickets.json`

# 

# The application uses JSON file storage.

# 

# \- Creates an empty storage file if it does not exist.

# \- Handles empty JSON files.

# \- Detects malformed JSON data.

# \- Handles file permission errors.

# \- Prevents accidental overwriting of malformed JSON data.

# 

# \## 10. Testing

# 

# The project includes test cases covering:

# 

# 1\. Valid ticket creation.

# 2\. Blank requester name.

# 3\. Invalid email.

# 4\. Invalid priority.

# 5\. Unknown ticket search.

# 6\. Case-insensitive partial search.

# 7\. Update persistence.

# 8\. Unknown ticket deletion.

# 9\. Missing JSON file.

# 10\. Malformed JSON.

# 11\. Duplicate ticket IDs.

# 

# Run automated tests using:

# 

# ```bash

# python -m unittest discover -s tests -v

# ```

# 

# \## 11. Error Handling

# 

# The application handles common errors such as:

# 

# \- FileNotFoundError

# \- JSONDecodeError

# \- PermissionError

# \- Invalid user input

# \- Duplicate ticket IDs

# 

# \## 12. Limitations

# 

# \- This is a local command-line application.

# \- It is designed for educational and small-scale use.

# \- It does not include login authentication.

# \- It does not support multiple users working simultaneously.

# \- Email validation does not verify whether an email address actually exists.

# 

# \## 13. Future Enhancements

# 

# Possible future improvements include:

# 

# \- Admin and Staff Login.

# \- Role-Based Access Control.

# \- Graphical User Interface (GUI).

# \- Database Integration using SQLite.

# \- Email Notifications.

# \- Ticket Assignment Management.

# \- Web-Based Helpdesk Application.

# 

# \## 14. Conclusion

# 

# The IT Helpdesk Ticket Management System demonstrates practical Python programming concepts, including Object-Oriented Programming, modular design, JSON file handling, input validation, exception handling, and testing.

# 

# It provides a simple solution for managing internal IT support tickets and can be extended into a larger helpdesk management application.

