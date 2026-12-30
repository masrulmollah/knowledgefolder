import streamlit as st
import random

st.set_page_config(page_title='Chapter 2 Quiz - Responsibilities', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 2: Responsibilities')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Who is primarily responsible for preparing the financial statements?', ['External auditor', 'Management', 'Shareholders', 'Tax authority'], 1, 'Management is responsible for preparing the financial statements.'), ('Who is primarily responsible for preventing and detecting fraud?', ['Management and those charged with governance', 'External auditor alone', 'Internal auditor alone', 'The bank'], 0, 'Primary responsibility rests with management and those charged with governance.'), ('An error is best described as:', ['An intentional misstatement', 'An unintentional misstatement', 'A control deficiency only', 'A regulatory fine'], 1, 'An error is an unintentional misstatement or omission.'), ('Which standard addresses related parties in an audit?', ['ISA 550', 'ISA 570', 'ISA 700', 'ISA 210'], 0, 'ISA 550 addresses related parties.')], 'Medium': [("What is the auditor's objective regarding fraud?", ['Guarantee that no fraud exists', 'Obtain reasonable assurance that the financial statements are free from material misstatement due to fraud or error', 'Prevent all fraud', 'Report every suspicion publicly'], 1, 'The auditor seeks reasonable assurance regarding material misstatement.'), ('When significant internal control deficiencies are identified, the auditor should normally:', ['Ignore them if no misstatement is found', 'Communicate them in writing to those charged with governance', "Take over management's controls", 'Immediately resign in every case'], 1, 'Significant deficiencies are communicated in writing on a timely basis.'), ('Which action could constitute tipping off?', ['Reporting suspicion through the required confidential channel', 'Warning a suspected money launderer that a report has been made', 'Documenting audit evidence', 'Consulting the engagement partner'], 1, 'Alerting the suspect can prejudice an investigation and constitute tipping off.'), ('Why can related party transactions create higher audit risk?', ['They are always illegal', 'They may not occur on normal market terms and can be difficult to identify', 'They are always immaterial', 'They require no disclosure'], 1, "Related parties may involve non-arm's-length terms and undisclosed relationships.")], 'Hard': [('An auditor identifies suspected non-compliance involving senior management. What is the most appropriate first escalation, unless prohibited by law?', ['The media', 'A higher level of authority such as the audit committee', 'All employees', 'Customers'], 1, 'The matter should be escalated to a higher level of authority, with legal advice considered where needed.'), ('A small immaterial payroll fraud is discovered. Which statement is most accurate?', ['It is irrelevant to the audit', 'It may affect control assessment and must be considered even if not material to the statements', 'It automatically requires an adverse opinion', 'The auditor becomes responsible for recovery'], 1, 'Even an immaterial fraud can affect risk, integrity and control assessments.'), ('Which best explains the expectations gap?', ['Difference between budget and actual results', "Gap between what users expect auditors to do and auditors' actual legal and professional responsibilities", 'Difference between audit fee and cost', 'Difference between internal and external audit'], 1, "The expectations gap concerns misunderstanding of the auditor's role and assurance."), ('Management refuses to extend a going concern assessment that covers less than the required period. The main audit consequence is:', ['Automatic clean opinion', 'Potential inability to obtain sufficient appropriate evidence', 'The auditor prepares the forecast', 'No consequence'], 1, 'Refusal may create a scope limitation because sufficient evidence cannot be obtained.')]}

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
