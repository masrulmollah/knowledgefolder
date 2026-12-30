import streamlit as st
import random

st.set_page_config(page_title='Chapter 5 Quiz - The Bangladesh Labour Act, 2006 and Labour Rules, 2015', page_icon='👷', layout="wide")
st.title('👷 Corporate Laws & Practices Quiz')
st.subheader('Chapter 5: The Bangladesh Labour Act, 2006 and Labour Rules, 2015')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Ordinary daily working hours for an adult worker are:', ['6', '8', '10', '12'], 1, 'Section 100 provides an ordinary maximum of eight hours.'), ('Ordinary weekly working hours are:', ['40', '44', '48', '60'], 2, 'Section 102 provides an ordinary maximum of 48 hours.'), ('Casual leave with full wages per calendar year is:', ['7 days', '10 days', '14 days', '21 days'], 1, 'Section 115 allows ten days.'), ('Festival holidays with wages per calendar year are:', ['8', '10', '11', '14'], 2, 'Section 118 provides 11 festival holidays.')], 'Medium': [('Maternity benefit ordinarily covers:', ['8 weeks total', '12 weeks total', '8 weeks before and 8 weeks after delivery', '6 months'], 2, 'Section 46 provides eight weeks before and eight weeks after delivery.'), ('Overtime allowance is paid at:', ['Ordinary rate', '1.5 times', 'Twice the ordinary specified wage rate', 'Three times'], 2, 'Section 108 provides twice the ordinary basic wage and stated allowances.'), ('Group insurance is required where how many permanent workers are employed?', ['40', '50', '100', '500'], 2, 'Section 99 uses the threshold of 100 permanent workers.'), ('A first-aid box or cupboard is required for every:', ['50 workers', '100 workers', '150 workers', '300 workers'], 2, 'Section 89 states at least one for every 150 workers.')], 'Hard': [('A permanent monthly-rated worker terminated under section 26 generally receives how much written notice?', ['30 days', '60 days', '90 days', '120 days'], 3, 'Section 26 provides 120 days for a permanent monthly-rated worker.'), ('A worker complaint to the employer under section 33 should generally be sent within:', ['7 days', '15 days', '30 days', '60 days'], 2, 'The complaint is sent within 30 days of being informed of its cause.'), ("Workers' funds receive 5% of prior-year net profit in which ratio?", ['70:20:10', '80:10:10', '60:20:20', '50:25:25'], 1, 'Section 234 specifies 80:10:10 for the Participation, Welfare and Foundation funds.'), ('For misconduct proceedings, the worker must receive at least how long to explain the written allegation?', ['3 days', '7 days', '14 days', '30 days'], 1, 'Section 24 requires at least seven days to explain.')]}

level = st.selectbox("Difficulty level", ["Easy", "Medium", "Hard"], key="level")
questions = QUESTION_BANK[level]

if "quiz_level" not in st.session_state or st.session_state.quiz_level != level:
    st.session_state.quiz_level = level
    st.session_state.answers = {}
    st.session_state.submitted = False

c1, c2, c3 = st.columns(3)
c1.metric("Questions", len(questions))
c2.metric("Level", level)
c3.metric("Pass mark", "70%")
st.progress({"Easy": 0.33, "Medium": 0.66, "Hard": 1.0}[level])

with st.form("quiz_form"):
    for i, q in enumerate(questions, start=1):
        prompt, options, correct, explanation = q
        st.markdown(f"### {i}. {prompt}")
        current = st.session_state.answers.get(i)
        selected_index = options.index(current) if current in options else None
        choice = st.radio("Select one answer", options, index=selected_index, key=f"q_{level}_{i}")
        st.session_state.answers[i] = choice
    submitted = st.form_submit_button("Submit quiz", type="primary", use_container_width=True)

if submitted:
    st.session_state.submitted = True

if st.session_state.submitted:
    score = 0
    for i, q in enumerate(questions, start=1):
        prompt, options, correct, explanation = q
        if st.session_state.answers.get(i) == options[correct]:
            score += 1
    pct = round(score / len(questions) * 100)
    st.divider()
    st.markdown("## Results")
    r1, r2, r3 = st.columns(3)
    r1.metric("Score", f"{score} / {len(questions)}")
    r2.metric("Percentage", f"{pct}%")
    r3.metric("Status", "Pass" if pct >= 70 else "Review & retry")
    if pct >= 70:
        st.success("Well done. You reached the pass mark.")
    else:
        st.warning("Review the explanations below and try again.")
    for i, q in enumerate(questions, start=1):
        prompt, options, correct, explanation = q
        answer = st.session_state.answers.get(i)
        right = options[correct]
        label = "Correct" if answer == right else "Review"
        with st.expander(f"Question {i}: {label}", expanded=answer != right):
            st.write(f"**Your answer:** {answer or 'Not answered'}")
            st.write(f"**Correct answer:** {right}")
            st.info(explanation)

if st.button("Reset this level", use_container_width=True):
    for i in range(1, len(questions) + 1):
        st.session_state.pop(f"q_{level}_{i}", None)
    st.session_state.answers = {}
    st.session_state.submitted = False
    st.rerun()

st.divider()
st.caption("Educational quiz based on the supplied ICAB Corporate Laws & Practices study material. Always check the latest applicable law, rules and regulatory updates before professional use.")
