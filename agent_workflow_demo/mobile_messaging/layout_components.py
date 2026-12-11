"""Mobile messaging layout components for agent workflow demo"""

from typing import Optional, List, Dict, Any

from .colors import (
    STATUS_COLORS,
    DEFAULT_STATUS_COLOR,
    OWN_MESSAGE_COLOR,
    OTHER_MESSAGE_COLOR,
    is_valid_hex_color,
)


def _validate_color(color: Any) -> str:
    """
    Validate a hex colour and return it unchanged.

    Args:
        color (Any): The colour value to validate

    Returns:
        str: The same colour string

    Raises:
        ValueError: If the colour is not a valid #RRGGBB string
    """
    if not is_valid_hex_color(color):
        raise ValueError(
            f"Invalid hex colour: {color!r}; expected #RRGGBB"
        )
    return color


class MessageInput:
    """
    Component for message input field in mobile messaging UI.

    This component handles text input and send functionality for mobile
    messaging.
    """

    def __init__(self, placeholder: str = "Type a message..."):
        self.placeholder = placeholder
        self.message_text = ""

    def update_message(self, text: str) -> None:
        """
        Update the message text.

        Args:
            text (str): The new message text
        """
        self.message_text = text

    def send_message(self) -> Optional[str]:
        """
        Send the current message and clear input.

        Returns:
            Optional[str]: The sent message text or None if empty
        """
        if not self.message_text.strip():
            return None

        message = self.message_text
        self.message_text = ""
        return message


class ConversationList:
    """
    Component for displaying conversation list in mobile messaging UI.

    This component manages and displays a list of conversations.
    """

    def __init__(self):
        self.conversations: List[Dict[str, Any]] = []

    def add_conversation(self, conversation: Dict[str, Any]) -> None:
        """
        Add a new conversation to the list.

        Args:
            conversation (Dict[str, Any]): Conversation data
        """
        self.conversations.append(conversation)

    def remove_conversation(self, conversation_id: str) -> bool:
        """
        Remove a conversation by ID.

        Args:
            conversation_id (str): The ID of the conversation to remove

        Returns:
            bool: True if removed, False if not found
        """
        for i, conv in enumerate(self.conversations):
            if conv.get("id") == conversation_id:
                del self.conversations[i]
                return True
        return False

    def get_conversations(self) -> List[Dict[str, Any]]:
        """
        Get all conversations.

        Returns:
            List[Dict[str, Any]]: List of conversation data
        """
        return self.conversations


class MessageItem:
    """
    Component for displaying individual message items in mobile messaging UI.

    This component represents a single message in the conversation.
    """

    def __init__(self, message_data: Dict[str, Any]):
        self.message_data = message_data

    def get_content(self) -> str:
        """
        Get the message content.

        Returns:
            str: The message content
        """
        return self.message_data.get("content", "")

    def get_sender(self) -> str:
        """
        Get the message sender.

        Returns:
            str: The sender name
        """
        return self.message_data.get("sender", "Unknown")

    def is_from_current_user(self) -> bool:
        """
        Check if the message is from the current user.

        Returns:
            bool: True if from current user, False otherwise
        """
        return self.message_data.get("is_from_current_user", False)

    def get_timestamp(self) -> str:
        """
        Get the message timestamp.

        Returns:
            str: The timestamp string
        """
        return self.message_data.get("timestamp", "")

    def get_color(self) -> str:
        """
        Get the background colour of the message.

        A valid 'color' entry in the message data wins. Otherwise own
        messages and other messages get their default colours.

        Returns:
            str: The colour as a #RRGGBB string, exactly as stored

        Raises:
            ValueError: If message_data has an invalid 'color' value
        """
        if "color" in self.message_data:
            return _validate_color(self.message_data["color"])
        if self.is_from_current_user():
            return OWN_MESSAGE_COLOR
        return OTHER_MESSAGE_COLOR


class StatusIndicator:
    """
    Component for displaying status indicators in mobile messaging UI.

    This component shows the status of messages (sent, delivered, read).
    """

    def __init__(self, status: str = "sent", color: Optional[str] = None):
        """
        Create a status indicator.

        Args:
            status (str): The initial status
            color (Optional[str]): Optional custom #RRGGBB colour

        Raises:
            ValueError: If a colour is given and is not valid hex
        """
        self.status = status
        self._color: Optional[str] = (
            None if color is None else _validate_color(color)
        )

    def update_status(self, new_status: str) -> None:
        """
        Update the status indicator.

        Args:
            new_status (str): The new status to display
        """
        self.status = new_status

    def get_status(self) -> str:
        """
        Get the current status.

        Returns:
            str: The current status
        """
        return self.status

    def is_delivered(self) -> bool:
        """
        Check if the message is delivered.

        Returns:
            bool: True if delivered, False otherwise
        """
        return self.status == "delivered"

    def is_read(self) -> bool:
        """
        Check if the message is read.

        Returns:
            bool: True if read, False otherwise
        """
        return self.status == "read"

    def set_color(self, color: str) -> None:
        """
        Set a custom colour that overrides the status colour.

        Args:
            color (str): The colour as a #RRGGBB string

        Raises:
            ValueError: If the colour is not valid hex
        """
        self._color = _validate_color(color)

    def get_color(self) -> str:
        """
        Get the current colour.

        Returns the custom colour if set, otherwise the colour for the
        current status, otherwise the default status colour.

        Returns:
            str: The colour as a #RRGGBB string
        """
        if self._color is not None:
            return self._color
        return STATUS_COLORS.get(self.status, DEFAULT_STATUS_COLOR)
