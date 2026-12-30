import streamlit as st
import random

st.set_page_config(page_title='Chapter 12 Quiz - Audit Completion', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 12: Audit Completion')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which is a completion procedure?', ['Final analytical review', 'Tendering', 'Client acceptance', 'Recruitment'], 0, 'Final analytics are performed at completion.'), ('Which standard addresses subsequent events?', ['ISA 560', 'ISA 300', 'ISA 550', 'ISA 210'], 0, 'ISA 560 addresses subsequent events.'), ('Who signs written representations for management?', ['The auditor', 'Appropriate management or directors', 'Shareholders individually', 'Customers'], 1, 'Appropriate management acknowledges its responsibilities in writing.'), ('Misstatements identified during the audit should generally be:', ['Accumulated unless clearly trivial', 'Deleted', 'Ignored if corrected', 'Reported publicly immediately'], 0, 'ISA 450 requires accumulation except for clearly trivial items.')], 'Medium': [('Final analytical procedures help the auditor assess whether:', ["The statements are consistent with the auditor's understanding", 'All fraud is eliminated', 'Controls are perfect', 'The fee is adequate'], 0, 'Completion analytics support the overall conclusion.'), ('An adjusting subsequent event provides evidence of:', ['Conditions existing at the reporting date', 'Only future conditions', 'Audit fee changes', 'Management integrity only'], 0, 'Adjusting events relate to conditions existing at the period end.'), ('A material non-adjusting event should normally be:', ['Ignored', 'Disclosed if material', 'Recorded as current-year revenue', 'Treated as an audit fee'], 1, 'Material non-adjusting events are disclosed rather than adjusted.'), ('Why review opening balances in an initial audit?', ['They may materially affect current-period statements', 'Only for tax', 'To change prior auditors', 'They never affect current results'], 0, 'Opening misstatements can affect current balances and performance.')], 'Hard': [('Management refuses to correct accumulated misstatements close to materiality. The auditor should:', ['Ignore them', 'Reassess materiality, consider aggregate effect, communicate with governance and evaluate the opinion', 'Increase profit', 'Delete the schedule'], 1, 'Completion requires aggregate evaluation, communication and reporting consequences.'), ('A major customer becomes bankrupt after year end due to financial problems existing before year end. This is usually:', ['A non-adjusting event', 'An adjusting event affecting receivable valuation', 'Irrelevant', 'An emphasis of matter automatically'], 1, 'The bankruptcy provides evidence about year-end recoverability.'), ('A material uncertainty over going concern is adequately disclosed. What is the normal reporting outcome?', ['Adverse opinion', 'Unmodified opinion with a Material Uncertainty Related to Going Concern section', 'Disclaimer', 'No going concern section'], 1, 'Adequate disclosure permits an unmodified opinion with a dedicated section.'), ('The going concern basis is inappropriate but management uses it. The likely opinion is:', ['Unmodified', 'Adverse', 'Qualified only in all cases', 'No report'], 1, 'Using an inappropriate basis is material and pervasive, leading to an adverse opinion.')]}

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
