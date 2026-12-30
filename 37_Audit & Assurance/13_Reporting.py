import streamlit as st
import random

st.set_page_config(page_title='Chapter 13 Quiz - Reporting', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 13: Reporting')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which standard addresses forming an audit opinion and reporting?', ['ISA 700', 'ISA 315', 'ISA 210', 'ISA 300'], 0, "ISA 700 addresses the auditor's report."), ('A qualified opinion commonly uses the words:', ['Except for', 'Nothing has come to our attention', 'Absolute assurance', 'No conclusion'], 0, "A qualified opinion is commonly expressed as 'except for'."), ('An adverse opinion applies when misstatement is:', ['Immaterial', 'Material and pervasive', 'Material but not pervasive', 'Only possible'], 1, 'A material and pervasive misstatement results in an adverse opinion.'), ('A disclaimer applies when inability to obtain evidence is:', ['Immaterial', 'Material and pervasive', 'Corrected', 'Only qualitative'], 1, 'A pervasive evidence limitation results in a disclaimer.')], 'Medium': [('An emphasis of matter paragraph:', ['Always modifies the opinion', 'Highlights a fundamental matter already properly presented or disclosed without modifying the opinion', 'Replaces a qualified opinion', 'Is used only for fraud'], 1, 'It draws attention without changing the opinion.'), ('Key audit matters are selected from matters:', ['Communicated with those charged with governance', 'Chosen by shareholders after reporting', 'Found on social media', 'Below all risk thresholds'], 0, 'KAMs come from significant matters communicated with governance.'), ('Where is a significant internal control deficiency communicated?', ['Only in the public audit opinion', 'In writing to those charged with governance', 'Only to customers', 'Nowhere'], 1, 'ISA 265 requires written communication to governance.'), ('A material but not pervasive scope limitation leads to:', ['Qualified opinion', 'Adverse opinion', 'Unmodified opinion', 'Emphasis only'], 0, 'A material but non-pervasive evidence limitation leads to a qualified opinion.')], 'Hard': [('Management omits a material disclosure, and the effect is pervasive. Which opinion is appropriate?', ['Disclaimer', 'Adverse', 'Qualified only', 'Unmodified with emphasis'], 1, 'A pervasive material misstatement leads to an adverse opinion.'), ('Prior-period statements were audited by another auditor. Where may this be highlighted?', ['Other Matter paragraph', 'Basis for adverse opinion always', 'KAM only', 'Management responsibilities'], 0, 'An Other Matter paragraph may refer to the predecessor auditor.'), ('Other information materially contradicts the audited statements and management refuses correction. What should the auditor do?', ['Ignore it', 'Take action under ISA 720, including describing the inconsistency or modifying the opinion if the financial statements are misstated', 'Automatically resign without communication', 'Change materiality'], 1, 'The response depends on whether the misstatement is in the statements or other information.'), ('The going concern basis is appropriate, but a material uncertainty is inadequately disclosed. What happens?', ['Unmodified opinion with emphasis only', 'Qualified or adverse opinion depending on pervasiveness', 'Disclaimer automatically', 'No reporting impact'], 1, 'Inadequate disclosure is a material misstatement requiring a modified opinion.')]}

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
