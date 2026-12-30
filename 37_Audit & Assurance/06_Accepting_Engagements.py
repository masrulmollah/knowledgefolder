import streamlit as st
import random

st.set_page_config(page_title='Chapter 6 Quiz - Accepting Engagements', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 6: Accepting Engagements')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('A tender is best described as:', ['A legal opinion', 'A bid for an engagement', 'An audit report', 'A control test'], 1, "A tender is a bid setting out the firm's suitability and proposed fee."), ('Lowballing means:', ['Charging above market rate', 'Charging below market rate to win work', 'Billing late', 'Using contingent fees'], 1, 'Lowballing is quoting below the market rate.'), ('Which document records agreed audit terms?', ['Management letter', 'Engagement letter', 'Bank confirmation', 'Audit adjustment'], 1, 'The engagement letter documents the terms.'), ('Who normally appoints the auditor at a general meeting?', ['Employees', 'Shareholders', 'Suppliers', 'The audit team'], 1, 'Members or shareholders normally appoint the auditor.')], 'Medium': [('Before accepting a new audit, the proposed auditor should normally:', ['Ignore the existing auditor', 'Communicate with the existing auditor with client authority', 'Issue an opinion', 'Perform final analytics'], 1, 'Professional communication helps identify matters relevant to acceptance.'), ('Which factor most directly affects client acceptance risk?', ['Office furniture', 'Management integrity', 'Website colour', 'Number of invoices only'], 1, 'Management integrity is a key acceptance consideration.'), ('If a client refuses permission to contact the previous auditor, the proposed auditor should:', ['Automatically accept', 'Carefully consider the impact on acceptance', 'Issue an adverse opinion', 'Contact the media'], 1, 'Refusal is a warning indicator and must be considered carefully.'), ('Which item belongs in an audit engagement letter?', ['Guarantee of fraud detection', 'Objective and scope of the audit', 'Guaranteed unmodified opinion', 'Future share price'], 1, 'The letter describes the objective, scope, responsibilities and reporting arrangements.')], 'Hard': [('A statutory audit client asks to change to a review to reduce work. What is the correct response?', ['Agree immediately', 'Do not reduce the statutory assurance requirement', 'Change without documentation', 'Let management select procedures'], 1, 'A statutory audit must provide the legally required reasonable assurance.'), ('A prospective client has strong profits but management refuses predecessor communication. What is the strongest conclusion?', ['Profit eliminates acceptance risk', 'Refusal raises integrity concerns that may justify declining', 'Accept because fees are high', 'Only increase materiality'], 1, 'Refusal may indicate integrity issues and can prevent proper acceptance.'), ('Why can lowballing create an ethical threat even if not prohibited?', ['It can create pressure to reduce necessary work to recover costs', 'It guarantees poor controls', 'It changes accounting standards', 'It prevents planning'], 0, 'An unrealistic fee can create a self-interest threat to audit quality.'), ('A review engagement for forecasts should specify intended use and distribution because:', ['Forecasts are always public', 'This clarifies scope, users and limits misunderstanding or unintended reliance', 'It raises assurance to absolute', 'It removes uncertainty'], 1, 'Clear terms help define users, use and responsibility for uncertain prospective information.')]}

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
        choice = st.radio("Select one answer", options, index=options.index(current) if current in options else None, key=f"q_{level}_{i}")
        st.session_state.answers[i] = choice
    submitted = st.form_submit_button("Submit quiz", type="primary", use_container_width=True)

if submitted:
    st.session_state.submitted = True

if st.session_state.submitted:
    score = 0
    for i, q in enumerate(questions, start=1):
        prompt, options, correct, explanation = q
        answer = st.session_state.answers.get(i)
        if answer == options[correct]:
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
        with st.expander(f"Question {i}: {'Correct' if answer == right else 'Review'}", expanded=answer != right):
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
st.caption("Educational quiz based on the supplied Audit & Assurance study material. Always refer to the latest applicable standards and regulations for professional work.")
