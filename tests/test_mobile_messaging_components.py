"""Test suite for mobile messaging layout components"""

import pytest
from agent_workflow_demo.mobile_messaging import (
    MessageInput,
    ConversationList,
    MessageItem,
    StatusIndicator
)

def test_message_input_initialization():
    """Test MessageInput component initialization."""
    input_component = MessageInput()
    assert input_component.placeholder == "Type a message..."
    assert input_component.message_text == ""
    
    input_component = MessageInput(placeholder="Send message")
    assert input_component.placeholder == "Send message"


def test_message_input_update_message():
    """Test updating message text in MessageInput."""
    input_component = MessageInput()
    input_component.update_message("Hello World")
    assert input_component.message_text == "Hello World"


def test_message_input_send_message():
    """Test sending message from MessageInput."""
    input_component = MessageInput()
    input_component.update_message("Hello World")
    
    sent_message = input_component.send_message()
    assert sent_message == "Hello World"
    assert input_component.message_text == ""


def test_message_input_send_empty_message():
    """Test sending empty message from MessageInput."""
    input_component = MessageInput()
    
    sent_message = input_component.send_message()
    assert sent_message is None
    
    input_component.update_message("   ")
    sent_message = input_component.send_message()
    assert sent_message is None


def test_conversation_list_initialization():
    """Test ConversationList component initialization."""
    conv_list = ConversationList()
    assert conv_list.conversations == []


def test_conversation_list_add_conversation():
    """Test adding conversation to ConversationList."""
    conv_list = ConversationList()
    
    conversation = {
        "id": "1",
        "name": "John Doe",
        "last_message": "Hello"
    }
    
    conv_list.add_conversation(conversation)
    assert len(conv_list.conversations) == 1
    assert conv_list.conversations[0] == conversation


def test_conversation_list_remove_conversation():
    """Test removing conversation from ConversationList."""
    conv_list = ConversationList()
    
    conversation1 = {"id": "1", "name": "John Doe"}
    conversation2 = {"id": "2", "name": "Jane Smith"}
    
    conv_list.add_conversation(conversation1)
    conv_list.add_conversation(conversation2)
    
    # Remove existing conversation
    result = conv_list.remove_conversation("1")
    assert result is True
    assert len(conv_list.conversations) == 1
    assert conv_list.conversations[0]["id"] == "2"
    
    # Try to remove non-existing conversation
    result = conv_list.remove_conversation("3")
    assert result is False
    assert len(conv_list.conversations) == 1


def test_conversation_list_get_conversations():
    """Test getting all conversations from ConversationList."""
    conv_list = ConversationList()
    
    conversation1 = {"id": "1", "name": "John Doe"}
    conversation2 = {"id": "2", "name": "Jane Smith"}
    
    conv_list.add_conversation(conversation1)
    conv_list.add_conversation(conversation2)
    
    conversations = conv_list.get_conversations()
    assert len(conversations) == 2
    assert conversations[0] == conversation1
    assert conversations[1] == conversation2


def test_message_item_initialization():
    """Test MessageItem component initialization."""
    message_data = {
        "content": "Hello World",
        "sender": "John Doe",
        "is_from_current_user": True,
        "timestamp": "10:30 AM"
    }
    
    message_item = MessageItem(message_data)
    assert message_item.message_data == message_data


def test_message_item_get_content():
    """Test getting message content from MessageItem."""
    message_data = {"content": "Hello World"}
    message_item = MessageItem(message_data)
    
    assert message_item.get_content() == "Hello World"
    
    # Test with missing content
    message_data_no_content = {}
    message_item_no_content = MessageItem(message_data_no_content)
    assert message_item_no_content.get_content() == ""


def test_message_item_get_sender():
    """Test getting message sender from MessageItem."""
    message_data = {"sender": "John Doe"}
    message_item = MessageItem(message_data)
    
    assert message_item.get_sender() == "John Doe"
    
    # Test with missing sender
    message_data_no_sender = {}
    message_item_no_sender = MessageItem(message_data_no_sender)
    assert message_item_no_sender.get_sender() == "Unknown"


def test_message_item_is_from_current_user():
    """Test checking if message is from current user."""
    message_data = {"is_from_current_user": True}
    message_item = MessageItem(message_data)
    
    assert message_item.is_from_current_user() is True
    
    # Test with False value
    message_data_false = {"is_from_current_user": False}
    message_item_false = MessageItem(message_data_false)
    assert message_item_false.is_from_current_user() is False
    
    # Test with missing key
    message_data_missing = {}
    message_item_missing = MessageItem(message_data_missing)
    assert message_item_missing.is_from_current_user() is False


def test_message_item_get_timestamp():
    """Test getting message timestamp from MessageItem."""
    message_data = {"timestamp": "10:30 AM"}
    message_item = MessageItem(message_data)
    
    assert message_item.get_timestamp() == "10:30 AM"
    
    # Test with missing timestamp
    message_data_no_timestamp = {}
    message_item_no_timestamp = MessageItem(message_data_no_timestamp)
    assert message_item_no_timestamp.get_timestamp() == ""


def test_status_indicator_initialization():
    """Test StatusIndicator component initialization."""
    status_indicator = StatusIndicator()
    assert status_indicator.status == "sent"
    
    status_indicator = StatusIndicator(status="delivered")
    assert status_indicator.status == "delivered"


def test_status_indicator_update_status():
    """Test updating status in StatusIndicator."""
    status_indicator = StatusIndicator()
    
    status_indicator.update_status("delivered")
    assert status_indicator.get_status() == "delivered"
    
    status_indicator.update_status("read")
    assert status_indicator.get_status() == "read"


def test_status_indicator_get_status():
    """Test getting current status from StatusIndicator."""
    status_indicator = StatusIndicator(status="sent")
    assert status_indicator.get_status() == "sent"
    
    status_indicator.update_status("delivered")
    assert status_indicator.get_status() == "delivered"


def test_status_indicator_is_delivered():
    """Test checking if message is delivered."""
    status_indicator = StatusIndicator(status="sent")
    assert status_indicator.is_delivered() is False
    
    status_indicator.update_status("delivered")
    assert status_indicator.is_delivered() is True
    
    status_indicator.update_status("read")
    assert status_indicator.is_delivered() is False


def test_status_indicator_is_read():
    """Test checking if message is read."""
    status_indicator = StatusIndicator(status="sent")
    assert status_indicator.is_read() is False
    
    status_indicator.update_status("read")
    assert status_indicator.is_read() is True
    
    status_indicator.update_status("delivered")
    assert status_indicator.is_read() is False


def test_component_integration():
    """Test integration between different components."""
    # Create a conversation list
    conv_list = ConversationList()
    
    # Add some conversations
    conv_list.add_conversation({
        "id": "1",
        "name": "John Doe",
        "last_message": "Hello"
    })
    
    conv_list.add_conversation({
        "id": "2",
        "name": "Jane Smith",
        "last_message": "Hi there"
    })
    
    # Test getting conversations
    conversations = conv_list.get_conversations()
    assert len(conversations) == 2
    
    # Test message input functionality
    message_input = MessageInput(placeholder="Type your message")
    message_input.update_message("Hello John!")
    sent_message = message_input.send_message()
    assert sent_message == "Hello John!"
    
    # Test status indicator
    status = StatusIndicator(status="sent")
    assert status.is_delivered() is False
    assert status.is_read() is False
    
    status.update_status("delivered")
    assert status.is_delivered() is True
    assert status.is_read() is False