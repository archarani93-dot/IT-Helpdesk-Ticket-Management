from storage import JSONStorage
from ticket_manager import TicketManager
from validators import CATEGORIES, PRIORITIES, STATUSES


# ==========================================
# DISPLAY SINGLE TICKET
# ==========================================

def show_ticket(ticket):

    print("\n" + "-" * 65)
    print(f"Ticket ID       : {ticket.ticket_id}")
    print(f"Requester       : {ticket.requester_name}")
    print(f"Email           : {ticket.requester_email}")
    print(f"Category        : {ticket.category}")
    print(f"Description     : {ticket.description}")
    print(f"Priority        : {ticket.priority}")
    print(f"Status          : {ticket.status}")
    print(f"Assigned To     : {ticket.assigned_to or 'Not assigned'}")
    print(f"Created At      : {ticket.created_at}")
    print(f"Updated At      : {ticket.updated_at}")
    print("-" * 65)


# ==========================================
# DISPLAY ALL TICKETS
# ==========================================

def show_tickets(tickets):

    if not tickets:
        print("\nNo tickets found.")
        return

    print(f"\nTotal Tickets: {len(tickets)}")

    for ticket in tickets:
        show_ticket(ticket)


# ==========================================
# CHOOSE OPTION
# ==========================================

def choose_option(prompt, options):

    print(f"\nAvailable options: {', '.join(options)}")

    return input(prompt).strip()


# ==========================================
# 1. CREATE TICKET
# ==========================================

def create_ticket(manager):

    print("\n========== CREATE NEW TICKET ==========")

    try:

        name = input("Requester name: ").strip()
        email = input("Requester email: ").strip()

        category = choose_option("Category: ", CATEGORIES)

        description = input("Issue description: ").strip()

        priority = choose_option(
            "Priority [default Medium]: ",
            PRIORITIES
        ) or "Medium"

        assigned = input("Assigned to (optional): ").strip()

        ticket = manager.create_ticket(
            name,
            email,
            category,
            description,
            priority,
            assigned
        )

        print("\nTicket created successfully!")
        print("Ticket ID:", ticket.ticket_id)

    except ValueError as error:
        print("\nValidation Error:", error)

    except OSError as error:
        print("\nStorage Error:", error)


# ==========================================
# 2. VIEW ALL TICKETS
# ==========================================

def view_all_tickets(manager):

    print("\n========== ALL TICKETS ==========")

    try:

        tickets = manager.get_all()

        print("DEBUG: Tickets loaded:", len(tickets))

        show_tickets(tickets)

    except (ValueError, OSError) as error:

        print("Unable to display tickets:", error)

    input("\nPress Enter to return to Main Menu...")


# ==========================================
# 3. SEARCH TICKETS
# ==========================================

def search_tickets(manager):

    query = input(
        "\nEnter ticket ID, requester name or email: "
    ).strip()

    results = manager.search(query)

    show_tickets(results)

    input("\nPress Enter to continue...")


# ==========================================
# 4. FILTER TICKETS
# ==========================================

def filter_tickets(manager):

    print("\n========== FILTER TICKETS ==========")

    print("1. Filter by Status")
    print("2. Filter by Priority")
    print("3. Filter by Category")

    choice = input("\nChoose filter: ").strip()

    fields = {
        "1": ("status", STATUSES),
        "2": ("priority", PRIORITIES),
        "3": ("category", CATEGORIES)
    }

    if choice not in fields:

        print("Invalid filter choice.")
        return

    field, options = fields[choice]

    value = choose_option(
        f"Enter {field}: ",
        options
    )

    try:

        results = manager.filter_tickets(field, value)

        show_tickets(results)

    except ValueError as error:

        print("Filter Error:", error)

    input("\nPress Enter to continue...")


# ==========================================
# 5. UPDATE TICKET
# ==========================================

def update_ticket(manager):

    ticket_id = input(
        "\nEnter ticket ID to update: "
    ).strip()

    ticket = manager.find_by_id(ticket_id)

    if ticket is None:

        print("Ticket ID not found.")
        return

    show_ticket(ticket)

    print("\n========== UPDATE TICKET ==========")

    print("1. Update Priority")
    print("2. Update Status")
    print("3. Update Description")
    print("4. Update Assignee")

    choice = input("\nChoose field: ").strip()

    try:

        if choice == "1":

            value = choose_option(
                "New priority: ",
                PRIORITIES
            )

            updated = manager.update_ticket(
                ticket_id,
                priority=value
            )

        elif choice == "2":

            value = choose_option(
                "New status: ",
                STATUSES
            )

            updated = manager.update_ticket(
                ticket_id,
                status=value
            )

        elif choice == "3":

            value = input(
                "New description: "
            ).strip()

            updated = manager.update_ticket(
                ticket_id,
                description=value
            )

        elif choice == "4":

            value = input(
                "New assignee: "
            ).strip()

            updated = manager.update_ticket(
                ticket_id,
                assigned_to=value
            )

        else:

            print("Invalid choice.")
            return

        print("\nTicket updated successfully!")

        show_ticket(updated)

    except ValueError as error:

        print("Validation Error:", error)

    except OSError as error:

        print("Storage Error:", error)

    input("\nPress Enter to continue...")


# ==========================================
# 6. RESOLVE TICKET
# ==========================================

def resolve_ticket(manager):

    ticket_id = input(
        "\nEnter ticket ID to resolve: "
    ).strip()

    try:

        ticket = manager.resolve_ticket(ticket_id)

        if ticket is None:

            print("Ticket ID not found.")

        else:

            print("\nTicket marked as Resolved!")

            show_ticket(ticket)

    except (ValueError, OSError) as error:

        print("Resolve Error:", error)

    input("\nPress Enter to continue...")


# ==========================================
# 7. DELETE TICKET
# ==========================================

def delete_ticket(manager):

    ticket_id = input(
        "\nEnter ticket ID to delete: "
    ).strip()

    ticket = manager.find_by_id(ticket_id)

    if ticket is None:

        print("Ticket ID not found.")
        return

    show_ticket(ticket)

    confirm = input(
        "\nAre you sure you want to delete this ticket? (yes/no): "
    ).strip().casefold()

    if confirm not in ("yes", "y"):

        print("Deletion cancelled.")
        return

    try:

        manager.delete_ticket(ticket_id)

        print("\nTicket deleted successfully!")

    except OSError as error:

        print("Storage Error:", error)

    input("\nPress Enter to continue...")


# ==========================================
# 8. TICKET SUMMARY
# ==========================================

def show_summary(manager):

    summary = manager.summary()

    print("\n========== TICKET SUMMARY ==========")

    print("Total Tickets:", summary["total"])

    print("\n--- STATUS SUMMARY ---")

    for key, count in summary["by_status"].items():

        print(f"{key}: {count}")

    print("\n--- PRIORITY SUMMARY ---")

    for key, count in summary["by_priority"].items():

        print(f"{key}: {count}")

    print("===================================")

    input("\nPress Enter to continue...")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    try:

        manager = TicketManager(
            JSONStorage("data/tickets.json")
        )

    except (ValueError, OSError) as error:

        print("\nUnable to load ticket storage:", error)

        return

    while True:

        print("\n" + "=" * 45)

        print("       IT HELPDESK TICKET MANAGEMENT")

        print("=" * 45)

        print("1. Create a new ticket")
        print("2. View all tickets")
        print("3. Search tickets")
        print("4. Filter tickets")
        print("5. Update ticket details")
        print("6. Mark ticket as resolved")
        print("7. Delete ticket")
        print("8. View text summary")
        print("9. Exit")

        choice = input(
            "\nEnter your choice: "
        ).strip()

        print("\nDEBUG CHOICE:", repr(choice))

        if choice == "1":

            create_ticket(manager)

        elif choice == "2":

            print("\nDEBUG: OPTION 2 SELECTED")

            view_all_tickets(manager)

        elif choice == "3":

            search_tickets(manager)

        elif choice == "4":

            filter_tickets(manager)

        elif choice == "5":

            update_ticket(manager)

        elif choice == "6":

            resolve_ticket(manager)

        elif choice == "7":

            delete_ticket(manager)

        elif choice == "8":

            show_summary(manager)

        elif choice == "9":

            print("\nThank you for using IT Helpdesk Ticket Management System.")

            break

        else:

            print("\nInvalid menu choice. Please enter 1 to 9.")


# ==========================================
# PROGRAM START
# ==========================================

if __name__ == "__main__":

    main()