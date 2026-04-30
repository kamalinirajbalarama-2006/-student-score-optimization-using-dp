import streamlit as st
from dp_logic import max_score
from greedy_logic import greedy_score

st.title("📚 Student Score Optimization using DP")

st.write("Enter subject details:")

n = st.number_input("Number of Subjects", min_value=1, max_value=10, value=3)

hours = []
scores = []

for i in range(n):
    st.subheader(f"Subject {i+1}")
    h = st.number_input(f"Hours required (Subject {i+1})", min_value=1)
    s = st.number_input(f"Score gained (Subject {i+1})", min_value=1)
    hours.append(h)
    scores.append(s)

total_time = st.number_input("Total Available Study Time", min_value=1)

if st.button("Calculate"):
    dp_result = max_score(hours, scores, total_time)
    greedy_result = greedy_score(hours, scores, total_time)

    st.success(f"✅ DP Maximum Score: {dp_result}")
    st.info(f"⚡ Greedy Score: {greedy_result}")

    if dp_result != greedy_result:
        st.warning("Greedy does NOT give optimal result → DP is better!")