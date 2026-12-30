import streamlit as st
import random

st.set_page_config(page_title='Chapter 9 Quiz - Risk Assessment', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 9: Risk Assessment')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Audit risk is the risk of:', ['Business failure only', 'Expressing an inappropriate audit opinion', 'Any control deficiency', 'Low profit'], 1, 'Audit risk is the risk of an inappropriate opinion.'), ('Which is part of the risk of material misstatement?', ['Inherent risk', 'Detection risk only', 'Audit fee risk', 'Reputation only'], 0, 'Inherent and control risk make up the risk of material misstatement.'), ('Detection risk is primarily influenced by:', ["The auditor's procedures", "Management's controls only", 'Tax rates', 'Industry revenue'], 0, 'Detection risk is affected by the nature, timing and extent of audit procedures.'), ('A significant risk is generally located:', ['At the low end of inherent risk', 'Near the upper end of the spectrum of inherent risk', 'Outside the audit', 'Only in cash'], 1, 'Significant risks are at the upper end of the inherent risk spectrum.')], 'Medium': [('Which is an inherent risk factor?', ['Complexity', 'Subjectivity', 'Uncertainty', 'All of these'], 3, 'ISA 315 identifies complexity, subjectivity, change, uncertainty and fraud susceptibility.'), ('If control risk increases and acceptable audit risk is unchanged, detection risk should generally:', ['Increase', 'Decrease', 'Stay unlimited', 'Be ignored'], 1, 'The auditor needs lower detection risk through stronger or more extensive procedures.'), ('Which is a financial statement level risk?', ['Lack of competent finance personnel', 'One invoice error only', 'A single confirmation difference', 'One inventory item'], 0, 'A weak finance function can pervasively affect many assertions.'), ('What two dimensions position a risk on the inherent risk spectrum?', ['Fee and time', 'Likelihood and magnitude', 'Revenue and profit', 'Staff and location'], 1, 'The auditor evaluates likelihood and magnitude of potential misstatement.')], 'Hard': [('A complex fair value estimate uses an unobservable model and optimistic assumptions. Which risks dominate?', ['Complexity, subjectivity, uncertainty and bias', 'Only control risk', 'Only detection risk', 'No risk if approved'], 0, 'The estimate exhibits several inherent risk factors.'), ('A fully automated revenue stream leaves no observable manual evidence. The auditor may need to:', ['Rely only on inquiry', 'Test relevant automated and general IT controls', 'Ignore controls', 'Disclaim immediately'], 1, 'Where substantive procedures alone are insufficient, controls must be tested.'), ('Why must risk assessment avoid bias toward corroborative evidence?', ['To reduce fees', 'Professional scepticism requires consideration of contradictory evidence', 'Management prefers it', 'ISAs prohibit documentation'], 1, 'An unbiased assessment considers both supporting and contradictory information.'), ('A fraud by the finance manager affects supplier payments. Why can this create both assertion and financial statement level risk?', ['It affects payables/expenses and may indicate pervasive management bias or weak control environment', 'Fraud is never material', 'Only cash is affected', 'It changes the reporting framework'], 0, 'The specific balances and the broader control environment may both be affected.')]}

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
