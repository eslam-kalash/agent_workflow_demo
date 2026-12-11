"""Tests for colour constants and colour support in messaging components."""

from pathlib import Path

import pytest

from agent_workflow_demo.mobile_messaging import (
    DEFAULT_STATUS_COLOR,
    OTHER_MESSAGE_COLOR,
    OWN_MESSAGE_COLOR,
    STATUS_COLORS,
    MessageItem,
    StatusIndicator,
    is_valid_hex_color,
)

PACKAGE_DIR = (
    Path(__file__).resolve().parents[1]
    / 'agent_workflow_demo'
    / 'mobile_messaging'
)


# ---- constants -----------------------------------------------------

def test_status_colors_exact_values():
    assert STATUS_COLORS == {
        'sent': '#9E9E9E',
        'delivered': '#2196F3',
        'read': '#4CAF50',
    }


def test_other_constants_exact_values():
    assert DEFAULT_STATUS_COLOR == '#000000'
    assert OWN_MESSAGE_COLOR == '#DCF8C6'
    assert OTHER_MESSAGE_COLOR == '#FFFFFF'


def test_colors_module_exports_match_package():
    from agent_workflow_demo.mobile_messaging import colors
    assert colors.STATUS_COLORS is STATUS_COLORS
    assert colors.is_valid_hex_color is is_valid_hex_color


# ---- is_valid_hex_color ---------------------------------------------

@pytest.mark.parametrize('value', [
    '#4caf50', '#4CAF50', '#A1b2C3', '#000000', '#FFFFFF',
])
def test_is_valid_hex_color_accepts_valid(value):
    assert is_valid_hex_color(value) is True


@pytest.mark.parametrize('value', [
    '#4CAF5',
    '#4CAF500',
    '4CAF50',
    'A1B2C3',
    '#4CAF50\n',
    ' #4CAF50',
    '#4CAF50 ',
    '#ZZZZZZ',
    '#GGGGGG',
    '#FFF',
    '',
    'red',
    None,
    123,
    b'#4CAF50',
    ['#4CAF50'],
])
def test_is_valid_hex_color_rejects_invalid(value):
    assert is_valid_hex_color(value) is False


# ---- StatusIndicator ------------------------------------------------

def test_status_indicator_default_color():
    assert StatusIndicator().get_color() == '#9E9E9E'


@pytest.mark.parametrize('status,expected', [
    ('sent', '#9E9E9E'),
    ('delivered', '#2196F3'),
    ('read', '#4CAF50'),
    ('unknown', '#000000'),
    ('', '#000000'),
])
def test_status_indicator_color_per_status(status, expected):
    assert StatusIndicator(status).get_color() == expected


def test_status_is_still_first_positional_argument():
    indicator = StatusIndicator('read')
    assert indicator.get_status() == 'read'
    assert indicator.get_color() == '#4CAF50'


def test_color_follows_update_status():
    indicator = StatusIndicator()
    assert indicator.get_color() == '#9E9E9E'
    indicator.update_status('delivered')
    assert indicator.get_color() == '#2196F3'
    indicator.update_status('read')
    assert indicator.get_color() == '#4CAF50'
    indicator.update_status('bogus')
    assert indicator.get_color() == '#000000'


@pytest.mark.parametrize('status', ['sent', 'delivered', 'read', 'unknown'])
def test_constructor_color_overrides_any_status(status):
    assert StatusIndicator(status, color='#FF0000').get_color() == '#FF0000'


def test_constructor_color_keyword_only_use():
    assert StatusIndicator(color='#FF0000').get_color() == '#FF0000'


def test_override_persists_across_update_status():
    indicator = StatusIndicator('sent', color='#123456')
    assert indicator.get_color() == '#123456'
    indicator.update_status('delivered')
    assert indicator.get_color() == '#123456'
    indicator.update_status('read')
    assert indicator.get_color() == '#123456'


def test_set_color_changes_color_and_is_not_normalised():
    indicator = StatusIndicator()
    indicator.set_color('#00ff00')
    assert indicator.get_color() == '#00ff00'


def test_set_color_replaces_previous_override():
    indicator = StatusIndicator(color='#111111')
    indicator.set_color('#222222')
    assert indicator.get_color() == '#222222'


@pytest.mark.parametrize('bad', [
    'red', '#12345', '123456', '#GGGGGG', '#123456\n', '', None, 5,
])
def test_set_color_rejects_invalid(bad):
    indicator = StatusIndicator()
    with pytest.raises(ValueError):
        indicator.set_color(bad)


def test_failed_set_color_keeps_previous_color():
    indicator = StatusIndicator('delivered')
    with pytest.raises(ValueError):
        indicator.set_color('red')
    assert indicator.get_color() == '#2196F3'


@pytest.mark.parametrize('bad', ['bad', '#12345', 'FFFFFF', '#GGGGGG', ''])
def test_constructor_rejects_invalid_color(bad):
    with pytest.raises(ValueError):
        StatusIndicator(color=bad)


def test_invalid_color_error_message_includes_value():
    with pytest.raises(ValueError) as excinfo:
        StatusIndicator(color='nope')
    assert 'nope' in str(excinfo.value)


# ---- MessageItem ----------------------------------------------------

def test_message_item_own_message_color():
    item = MessageItem({'is_from_current_user': True})
    assert item.get_color() == '#DCF8C6'


def test_message_item_other_message_color():
    assert MessageItem({}).get_color() == '#FFFFFF'
    item = MessageItem({'is_from_current_user': False})
    assert item.get_color() == '#FFFFFF'


def test_message_item_custom_color_wins():
    assert MessageItem({'color': '#123456'}).get_color() == '#123456'
    item = MessageItem({'color': '#abcdef', 'is_from_current_user': True})
    assert item.get_color() == '#abcdef'


@pytest.mark.parametrize('bad', ['blue', '#12345', '123456', '', None, 7])
def test_message_item_invalid_color_raises_on_get_color(bad):
    item = MessageItem({'color': bad})
    with pytest.raises(ValueError):
        item.get_color()


def test_message_item_invalid_color_does_not_raise_at_construction():
    data = {'color': 'blue', 'content': 'hi'}
    item = MessageItem(data)
    assert item.message_data is data
    assert item.get_content() == 'hi'


def test_message_item_invalid_color_error_message_includes_value():
    with pytest.raises(ValueError) as excinfo:
        MessageItem({'color': 'blue'}).get_color()
    assert 'blue' in str(excinfo.value)


# ---- source hygiene (flake8-like, no external tool needed) ----------

@pytest.mark.parametrize('name', [
    'colors.py', 'layout_components.py', '__init__.py',
])
def test_source_files_have_clean_style(name):
    text = (PACKAGE_DIR / name).read_text(encoding='utf-8')
    assert text.endswith('\n')
    assert not text.endswith('\n\n')
    for number, line in enumerate(text.splitlines(), start=1):
        assert len(line) <= 79, '%s:%d too long' % (name, number)
        assert line == line.rstrip(), '%s:%d trailing space' % (name, number)


def test_layout_components_has_no_unused_dataclass_import():
    text = (PACKAGE_DIR / 'layout_components.py').read_text(encoding='utf-8')
    assert 'dataclass' not in text
