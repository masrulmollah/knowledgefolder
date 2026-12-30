import streamlit as st
import random

st.set_page_config(page_title='Chapter 8 Quiz - FRC Audit and Audit Firm Enlistment Rules, 2022', page_icon='📝', layout="wide")
st.title('📝 Corporate Laws & Practices Quiz')
st.subheader('Chapter 8: FRC Audit and Audit Firm Enlistment Rules, 2022')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which rule covers applications for enlistment?', ['Rule 3', 'Rule 7', 'Rule 12', 'Rule 19'], 0, 'Rule 3 covers applications by auditors and audit firms.'), ('The enlistment period is:', ['Six months', 'One year', 'Two years', 'Three years'], 1, 'Rule 7 sets a one-year period.'), ('Can one auditor apply as owner or partner of more than one audit firm?', ['Yes', 'No', 'Only online', 'Only with client approval'], 1, 'The Rules state the same auditor cannot do so.'), ('Which body receives the enlistment application?', ['Bangladesh Bank', 'Council or FRC', 'Stock exchange', 'RJSC only'], 1, 'The application is made to the Council.')], 'Medium': [('Renewal should be applied for how long before completion of the enlistment year?', ['One month', 'Two months', 'Three months', 'Six months'], 2, 'Rule 8 states three months prior.'), ('The selection committee must have at least:', ['Two members', 'Three members', 'Five members', 'Seven members'], 1, 'Rule 10 specifies not fewer than three members.'), ('The selection committee should complete inquiry or investigation within:', ['15 days', '30 days', '45 days', '60 days'], 1, 'Rule 10 gives 30 days.'), ('Annual enlistment fee for an individual financial-statement auditor is:', ['Tk 2,500', 'Tk 5,000', 'Tk 7,500', 'Tk 15,000'], 1, 'Schedule 2 states Tk 5,000.')], 'Hard': [('The Enlistment and Renewal Committee presents an application with recommendation within a maximum of:', ['30 days', '45 days', '60 days', '90 days'], 1, 'Rule 12 specifies 45 days from receipt.'), ("A successful applicant's enlistment certificate is issued within:", ['7 days', '15 days', '30 days', '45 days'], 2, 'Rule 14 states within 30 days, subject to the fee requirement.'), ('A structural or information change application is made in:', ['Form 1', 'Form 3', 'Form 5', 'Form 7'], 3, 'Rule 18 specifies Form 7.'), ('Which is a stated ground for rejection?', ['Complete information', 'Failure to pay fees', 'Valid practice certificate', 'Bangladesh citizenship'], 1, 'Rule 13 includes failure to pay fees as a rejection ground.')]}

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
