"""
Module for validating Zendesk tickets.
Contains functions to check ticket data and enforce rules.
"""


class TicketValidator:
    """
    This module contains functions to validate tickets from Zendesk.
    """

    VALID_PRIORITIES = ["low", "normal", "high", "urgent"]
    VALID_STATUSES = ["new", "open", "pending", "hold", "solved", "closed"]

    @staticmethod
    def validate_employee_id(employee_id: str) -> tuple[bool, str]:
        """
        Validate the employee ID.
        """
        if not employee_id or len(employee_id.strip()) < 6:
            return False, "Employee identifier must contain at least 6 characters."
        return True, "✓ Valid"

    @staticmethod
    def validate_subject(subject: str) -> tuple[bool, str]:
        """
        Validate the subject of a ticket.
        """
        if not subject or len(subject.strip()) < 5:
            return False, "Subject must contain at least 5 characters."
        if len(subject.strip()) > 150:
            return False, "Subject must contain no more than 150 characters."
        return True, "✓ Valid"

    @staticmethod
    def validate_description(description: str) -> tuple[bool, str]:
        """
        Validate the description of a ticket.
        """
        if not description or len(description.strip()) < 10:
            return False, "Description must contain at least 10 characters."
        return True, "✓ Valid"

    @staticmethod
    def validate_priority(priority: str) -> tuple[bool, str]:
        """
        Validate the priority of a ticket.
        """
        if priority.lower() not in TicketValidator.VALID_PRIORITIES:
            return (
                False,
                f"Invalid priority. Allowed values: "
                f"{TicketValidator.VALID_PRIORITIES}",
            )
        return True, "✓ Valid"

    @staticmethod
    def validate_ticket_id(ticket_id: int) -> tuple[bool, str]:
        """
        Validate the ticket ID.
        """
        if not isinstance(ticket_id, int) or ticket_id <= 0:
            return False, "Ticket ID must be a positive integer."
        return True, "✓ Valid"

    @staticmethod
    def validate_status(status: str) -> tuple[bool, str]:
        """
        Validate the status of a ticket.
        """
        if status.lower() not in TicketValidator.VALID_STATUSES:
            return (
                False,
                f"Invalid status. "
                f"Allowed values: {TicketValidator.VALID_STATUSES}.",
            )
        return True, "✓ Valid"

    @staticmethod
    def validate_create(
        subject: str, description: str, priority: str
    ) -> tuple[bool, list[str]]:
        """
        Validate inputs for creating a ticket.
        """
        errors = []
        for valid, msg in [
            TicketValidator.validate_subject(subject),
            TicketValidator.validate_description(description),
            TicketValidator.validate_priority(priority),
        ]:
            if not valid:
                errors.append(msg)

        return (len(errors) == 0, errors)

    @staticmethod
    def validate_update(
        ticket_id: int, status: str, comment: str
    ) -> tuple[bool, list[str]]:
        """
        Validate inputs for updating a ticket.
        """
        errors = []
        for valid, msg in [
            TicketValidator.validate_ticket_id(ticket_id),
            TicketValidator.validate_status(status),
        ]:
            if not valid:
                errors.append(msg)

        if comment and len(comment.strip()) < 3:
            errors.append(
                "Comment must contain at least 3 characters. "
                ""
            )
        return (len(errors) == 0, errors)
