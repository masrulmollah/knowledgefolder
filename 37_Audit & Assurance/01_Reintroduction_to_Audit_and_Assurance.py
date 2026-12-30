import streamlit as st
import random

st.set_page_config(page_title='Chapter 1 Quiz - Reintroduction to Audit and Assurance', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 1: Reintroduction to Audit and Assurance')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which level of assurance is normally provided by a financial statement audit?', ['Absolute', 'Reasonable', 'Limited', 'No assurance'], 1, 'An audit provides reasonable, not absolute, assurance.'), ('Which party prepares the subject matter information?', ['Practitioner', 'Responsible party', 'Intended user', 'Regulator'], 1, 'The responsible party prepares or is responsible for the subject matter information.'), ('A limited assurance conclusion is usually expressed in which form?', ['Positive', 'Absolute', 'Negative', 'Adverse'], 2, "Limited assurance is generally expressed negatively, such as 'nothing has come to our attention'."), ('Which is an essential element of an assurance engagement?', ['Guaranteed fraud detection', 'Suitable criteria', 'A public company', 'A tax return'], 1, 'Suitable criteria are needed to evaluate the subject matter.')], 'Medium': [('Which combination correctly describes a reasonable assurance engagement?', ['Moderate assurance and negative conclusion', 'High assurance and positive conclusion', 'Absolute assurance and positive conclusion', 'Low assurance and no report'], 1, 'Reasonable assurance is high and uses a positive form of conclusion.'), ('Why can an assurance engagement never provide absolute assurance?', ['The practitioner is not independent', 'Evidence and procedures have inherent limitations', 'Users do not read reports', 'Criteria are always subjective'], 1, 'Evidence, sampling, judgement and other inherent limitations prevent absolute assurance.'), ('Which is most likely to be a benefit of assurance?', ['Eliminating all business risk', 'Enhancing credibility of reported information', 'Guaranteeing future profit', 'Replacing management judgement'], 1, 'Independent assurance enhances credibility but does not eliminate business risk.'), ('A review of historical financial information normally involves more emphasis on:', ['Inquiry and analytical procedures', 'Full inspection of every transaction', 'Physical verification only', 'Legal due diligence only'], 0, 'Reviews mainly use inquiry and analytical procedures and provide limited assurance.')], 'Hard': [('A practitioner reports that nothing has come to their attention indicating a material control weakness. What does this wording imply?', ['Reasonable assurance', 'Limited assurance', 'Absolute assurance', 'No engagement'], 1, 'The negative wording is characteristic of limited assurance.'), ("In a due diligence engagement, the buyer is the intended user, the target's management is the responsible party, and budgets are the subject matter. What is still required before a conclusion can be expressed?", ['A statutory audit exemption', 'Suitable criteria and sufficient appropriate evidence', 'A public listing', 'A tax clearance certificate'], 1, 'Suitable criteria and sufficient appropriate evidence are core engagement elements.'), ('Compared with an audit, a forecast review generally provides less assurance mainly because:', ['The practitioner is less qualified', 'Future assumptions are inherently uncertain', 'Forecasts never use accounting policies', 'The report is always private'], 1, 'Prospective information depends on uncertain assumptions and events that have not yet occurred.'), ('Which statement best distinguishes an audit from another assurance engagement?', ['Only audits require evidence', 'An audit addresses historical financial statements under a reporting framework and gives reasonable assurance', 'Other assurance engagements never have criteria', 'Audits always detect fraud'], 1, 'An audit focuses on financial statements and provides reasonable assurance under the applicable framework.')]}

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
