import streamlit as st
import random

st.set_page_config(page_title='Chapter 14 Quiz - Other Assurance Engagements', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 14: Other Assurance Engagements')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which standard covers assurance engagements other than audits or reviews of historical financial information?', ['ISAE 3000', 'ISA 700', 'IAS 1', 'IFRS 9'], 0, 'ISAE 3000 covers other assurance engagements.'), ('A review of historical financial statements normally provides:', ['Absolute assurance', 'Limited assurance', 'No assurance', 'Reasonable assurance equal to audit'], 1, 'A review provides limited assurance.'), ('Which wording is typical of limited assurance?', ['In our opinion', 'Nothing has come to our attention', 'We guarantee', 'The statements are exact'], 1, 'Negative wording is typical of limited assurance.'), ('Prospective financial information is based mainly on:', ['Past invoices only', 'Assumptions about future events', 'Physical inventory only', 'Legal title only'], 1, 'Forecasts and projections depend on future assumptions.')], 'Medium': [('A review report should explain that procedures are:', ['Equivalent to an audit', 'Primarily inquiry and analytical procedures and substantially less than an audit', 'Only physical tests', 'Designed to detect every fraud'], 1, "A review's procedures are narrower than an audit's."), ('Why should an assurance report on forecasts include a caveat?', ['To avoid all responsibility', 'Actual results may differ materially because anticipated events may not occur as expected', 'To create absolute assurance', 'Because forecasts are prohibited'], 1, 'Prospective information is inherently uncertain.'), ('ISAE 3402 relates to:', ['Controls at a service organisation', 'Financial statement presentation', 'Tax returns', 'Inventory counts only'], 0, 'ISAE 3402 addresses assurance reports on service-organisation controls.'), ('ISAE 3410 relates to:', ['Greenhouse gas statements', 'Bank confirmations', 'Related parties', 'Audit sampling'], 0, 'ISAE 3410 addresses assurance on greenhouse gas statements.')], 'Hard': [('A review has a pervasive scope limitation. What conclusion is appropriate?', ['Qualified conclusion only', 'Disclaimer of conclusion', 'Positive audit opinion', 'Emphasis only'], 1, 'A pervasive limitation prevents the practitioner from expressing a conclusion.'), ('A review identifies a material and pervasive misstatement. The practitioner should:', ['Give an adverse conclusion', 'Give a disclaimer', 'Issue an unmodified conclusion', 'Convert automatically to an audit'], 0, 'A pervasive misstatement leads to an adverse conclusion.'), ('Why is agreeing terms especially important for non-statutory assurance work?', ['There is often less prescribed scope, increasing misunderstanding risk', 'It removes evidence requirements', 'It makes assurance absolute', 'It transfers responsibility to users'], 0, 'Clear terms define subject matter, criteria, scope, users and assurance level.'), ('A forecast report gives negative assurance on assumptions and a positive opinion on proper preparation. Why can it not provide reasonable assurance that results will occur?', ['The practitioner lacks competence', 'Future events and assumptions are inherently uncertain', 'The report is private', 'Forecasts use cash flows'], 1, 'No practitioner can verify that future events will unfold as assumed.')]}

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
