import streamlit as st
import random

st.title("🎯 Guess the Number Game")

# Initialize a random number in session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

st.write("I'm thinking of a number between 1 and 100. Can you guess it?")

guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

if st.button("Submit Guess"):
    number = st.session_state.number
    if guess < number:
        st.warning("Too low! Try again.")
    elif guess > number:
        st.warning("Too high! Try again.")
    else:
        st.success("🎉 Correct! You guessed the number!")
        if st.button("Play Again"):
            st.session_state.number = random.randint(1, 100)
