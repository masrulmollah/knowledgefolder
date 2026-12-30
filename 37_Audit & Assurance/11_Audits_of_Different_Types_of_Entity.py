import streamlit as st
import random

st.set_page_config(page_title='Chapter 11 Quiz - Audits of Different Types of Entity', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 11: Audits of Different Types of Entity')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which entity is most likely to require specialised audit considerations?', ['A bank', 'A normal small retailer', 'A simple service company', 'A sole trader with no audit'], 0, 'Banks are highly regulated and may have specialist requirements.'), ('The central purpose of public sector audit is:', ['Dividend growth', 'Accountability for public resources', 'Share price support', 'Client marketing'], 1, 'Public-sector audit supports accountability.'), ('Which is a public sector audit concept?', ['Regularity', 'Propriety', 'Value for money', 'All of these'], 3, 'Public audits often cover all three alongside financial statements.'), ('For many small NGOs, a key risk area is:', ['Cash donations and completeness of income', 'Complex derivatives only', 'Share options', 'Consolidation only'], 0, 'Cash and voluntary income can be difficult to control and verify.')], 'Medium': [('Why can analytical procedures be less predictive for a charity?', ['Charities have no records', 'Income may be uncertain and not directly related to expenditure', 'Auditors cannot use ratios', 'Charities have no controls'], 1, 'Voluntary income can lack stable relationships with expenditure.'), ('Restricted funds should be:', ['Used for any purpose', 'Tracked and applied only for the specified purpose', 'Excluded from records', 'Treated as revenue automatically'], 1, 'Restrictions must be respected and separately monitored.'), ('Which control best protects cash collection boxes?', ['One person opens and records them', 'Numbered sealed boxes and dual counting', 'No records', 'Monthly estimates only'], 1, 'Sealing, numbering and dual control improve completeness and safeguarding.'), ('A not-for-profit engagement should first clarify:', ['Only the fee', 'Statutory status, objective, scope, addressee and report form', 'Only tax status', 'Only bank balance'], 1, 'The exact reporting requirement and users must be established.')], 'Hard': [('A charity shop sells donated goods for cash. Why is completeness difficult to audit?', ['Cost of sales may not provide a reliable expectation and cash can be omitted before recording', 'All goods have invoices', 'Revenue is always banked', 'Donations are liabilities'], 0, 'Donated inventory and cash sales weaken normal predictive and documentary evidence.'), ('A public entity spends only within budget but obtains poor outcomes at high cost. Which audit dimension is most directly affected?', ['Regularity only', 'Value for money, especially efficiency and effectiveness', 'Propriety only', 'Financial reporting framework only'], 1, 'Budget compliance does not establish efficient or effective use of public resources.'), ("An NGO's constitution requires assurance on both financial statements and achievement of charitable objectives. What follows?", ['Only a standard statutory opinion is needed', 'The engagement scope and report must address both requirements', 'Objectives are irrelevant', 'The auditor becomes a trustee'], 1, 'The terms must cover both the financial and objective-related assurance.'), ('Why might a small NGO lead to a scope limitation?', ['It is not profitable', 'Informal records and weak segregation may prevent sufficient appropriate evidence on income completeness', 'It has volunteers', 'It receives grants'], 1, 'Weak records can prevent the auditor from obtaining sufficient evidence.')]}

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
