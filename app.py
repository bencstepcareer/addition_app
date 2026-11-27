import random

import streamlit as st

TOTAL_QUESTIONS = 5


def new_question():
    st.session_state.num1 = random.randint(1, 10)
    st.session_state.num2 = random.randint(1, 10)


def start_quiz():
    st.session_state.question_number = 1
    st.session_state.right_count = 0
    st.session_state.wrong_count = 0
    st.session_state.feedback = None
    new_question()


def check_answer():
    # The box is keyed by question number, so each question starts empty.
    answer = st.session_state[f"answer_{st.session_state.question_number}"]
    if answer is None:
        st.session_state.feedback = ("warning", "Please type an answer first.")
        return

    correct = st.session_state.num1 + st.session_state.num2
    if answer == correct:
        st.session_state.feedback = (
            "success",
            f"Congrats! You are correct! The answer is: {correct}",
        )
        st.session_state.right_count += 1
    else:
        st.session_state.feedback = (
            "error",
            f"Close, but the right answer is: {correct}",
        )
        st.session_state.wrong_count += 1

    st.session_state.question_number += 1
    new_question()


st.title("Addition Quiz")

# Streamlit reruns this file after every click, so progress lives in session_state.
if "question_number" not in st.session_state:
    start_quiz()

if st.session_state.feedback:
    kind, message = st.session_state.feedback
    getattr(st, kind)(message)

number = st.session_state.question_number

if number <= TOTAL_QUESTIONS:
    st.write(f"Question {number} of {TOTAL_QUESTIONS}")
    with st.form(f"question_form_{number}"):
        st.number_input(
            f"What is {st.session_state.num1} + {st.session_state.num2}?",
            value=None,
            step=1,
            key=f"answer_{number}",
        )
        st.form_submit_button("Submit", on_click=check_answer)
else:
    st.subheader("You are all done!")
    st.write(f"You got {st.session_state.right_count} correct.")
    st.write(f"You got {st.session_state.wrong_count} incorrect.")
    st.button("Play again", on_click=start_quiz)
