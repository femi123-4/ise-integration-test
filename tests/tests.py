"""
Tests for ../app.py

Run from the project directory (not the tests directory) with the invocation `pytest tests/tests.py`
"""
import streamlit as st
from streamlit.testing.v1 import AppTest

def test_button_increments_counter():
    """Test that the counter increments when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 1

    # Click the button
    at.button(key="increment").click().run()

    # Assert that the counter has been incremented
    assert at.session_state.count == 2

def test_button_decrements_counter():
    """Test that the counter decrement when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 1

    # Click the button
    at.button(key="decrement").click().run()

    # Assert that the counter has been decremented
    assert at.session_state.count == 0
    

def test_button_increments_counter_ten_x():
    """Test that the counter increments by 10 when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    at.checkbox(key="ten_x").check().run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 1

    # Click the button
    at.button(key="increment").click().run()

    # Assert that the counter has been incremented by 10
    assert at.session_state.count == 11

def test_button_decrements_counter_ten_x():
    """Test that the counter decrement by 10 when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    at.checkbox(key="ten_x").check().run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 10

    # Click the button
    at.button(key="decrement").click().run()

    # Assert that the counter has been decremented by 10
    assert at.session_state.count == 0
    

def test_button_decrements_counter_num_less_than_ten_ten_tx():
    """Test that the counter decrement by 10 when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    at.checkbox(key="ten_x").check().run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 5

    # Click the button
    at.button(key="decrement").click().run()

    # Assert that the counter has been decremented by 10
    assert at.session_state.count == 0
    
def test_toggle_does_not_reset_count():
    """Verify that changing the mode doesn't wipe the current count."""
    at = AppTest.from_file("app.py").run()
    
    at.session_state.count = 42
    at.run() # Simulate a refresh
    
    at.checkbox(key="ten_x").check().run()
    
    assert at.session_state.count == 42

def test_button_labels_change_with_mode():
    """Verify button text updates when 10x mode is toggled."""
    at = AppTest.from_file("app.py").run()
    
    # Default mode (1x)
    assert at.button(key="increment").label == "plus 1"
    
    # Toggle 10x mode
    at.checkbox(key="ten_x").check().run()
    assert at.button(key="increment").label == "plus 10"

def test_output_text_correct():
    """Test that the text shows the correct value."""
    at = AppTest.from_file("app.py").run()

    # Initialize session state
    at.session_state.count = 0
    at.session_state.ten_x = False

    # Increment once at 1x, once at 10x.
    at.button(key="increment").click().run()
    at.checkbox(key="ten_x").check().run()
    at.button(key="increment").click().run()

    # Check text value
    assert at.markdown[0].value == "Total count is 11"