import streamlit as st
import random

st.set_page_config(page_title='Chapter 5 Quiz - Quality Management', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 5: Quality Management')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [("Which standard addresses a firm's system of quality management?", ['ISQM 1', 'ISA 570', 'IFRS 15', 'IAS 2'], 0, "ISQM 1 addresses the firm's system of quality management."), ("Who has ultimate responsibility for the firm's SOQM?", ['Audit junior', 'Managing partner or equivalent leadership', 'Client management', 'Tax authority'], 1, 'Ultimate responsibility rests with firm leadership.'), ('A hot review occurs:', ['Before the report is issued', 'After the report is issued', 'Before client acceptance only', 'After five years'], 0, 'A hot or pre-issuance review occurs before the report is issued.'), ('A cold review occurs:', ['Before signing', 'After completion and issuance', 'During tendering only', 'Before planning'], 1, 'A cold or post-issuance review occurs after the engagement is completed.')], 'Medium': [('Which is NOT a resource category under quality management?', ['Human', 'Technological', 'Intellectual', 'Client profit'], 3, 'Resources include human, technological, intellectual and service providers, not client profit.'), ('An engagement quality reviewer should be:', ['A member of the engagement team', 'Independent of the engagement team', "The client's finance director", 'The audit junior'], 1, 'The EQR must be independent of the engagement team.'), ('What is the purpose of monitoring and remediation?', ['Only identify problems', 'Identify deficiencies and address their root causes', 'Increase fees', 'Replace engagement review'], 1, 'The process must both identify and remediate deficiencies.'), ('Which quality objective relates to difficult or contentious matters?', ['Avoid consultation', 'Appropriate consultation and resolution of differences', 'Client decides all issues', 'Delete documentation'], 1, 'Engagement performance requires consultation and resolution of differences.')], 'Hard': [('A firm accepts a technically complex audit despite lacking skills and time because the fee is attractive. Which SOQM component is most directly breached?', ['Acceptance and continuance', 'Information and communication only', 'Monitoring only', 'No component'], 0, 'Acceptance decisions must consider competence, capabilities, time and client integrity.'), ('Why is an EQR not a transfer of responsibility?', ['The reviewer signs the financial statements', 'The engagement partner remains responsible for the engagement and opinion', 'The client becomes responsible', 'The regulator assumes responsibility'], 1, 'The engagement partner retains full responsibility despite the independent review.'), ('What should remediation target beyond the immediate deficiency?', ['The audit fee', 'The root cause', 'The client logo', 'The reporting date'], 1, 'Effective remediation addresses the underlying root cause.'), ("A firm's culture rewards revenue growth even when teams cut audit work. Which component is most affected?", ['Governance and leadership', 'Only resources', 'Only documentation', 'Only external communication'], 0, 'Leadership must establish a culture where quality is not overridden by commercial considerations.')]}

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
