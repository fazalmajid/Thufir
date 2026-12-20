"""Enter in the notes editor continues Markdown lists."""

import pytest
from playwright.sync_api import expect


def _open_notes_editor(page, title: str):
    page.get_by_placeholder("Add a new task...").fill(title)
    page.get_by_placeholder("Add a new task...").press("Enter")
    row = page.get_by_text(title, exact=True)
    expect(row).to_be_visible()
    row.dblclick()
    notes = page.get_by_placeholder("Notes (Markdown supported)")
    expect(notes).to_be_visible()
    notes.click()
    return notes


@pytest.mark.parametrize(
    "typed, expected",
    [
        ("- one\n", "- one\n- "),
        ("* one\n", "* one\n* "),
        ("  - nested\n", "  - nested\n  - "),
        ("1. one\n", "1. one\n2. "),
        ("- [ ] todo\n", "- [ ] todo\n- [ ] "),
        ("- [x] done\n", "- [x] done\n- [ ] "),
        ("- one\n\n", "- one\n\n"),
        ("plain\n", "plain\n"),
    ],
)
def test_enter_continues_list(authed_page, marker, typed, expected):
    notes = _open_notes_editor(authed_page, f"{marker} list")
    for ch in typed:
        notes.press("Enter" if ch == "\n" else ch)
    # "- one\n\n": second Enter on the empty item should remove the marker
    assert notes.input_value() == expected


def test_enter_on_empty_item_ends_list(authed_page, marker):
    notes = _open_notes_editor(authed_page, f"{marker} exit")
    notes.press_sequentially("- one")
    notes.press("Enter")
    notes.press("Enter")
    assert notes.input_value() == "- one\n"


def test_enter_mid_line_splits_with_marker(authed_page, marker):
    notes = _open_notes_editor(authed_page, f"{marker} split")
    notes.press_sequentially("- onetwo")
    for _ in range(3):
        notes.press("ArrowLeft")
    notes.press("Enter")
    assert notes.input_value() == "- one\n- two"
