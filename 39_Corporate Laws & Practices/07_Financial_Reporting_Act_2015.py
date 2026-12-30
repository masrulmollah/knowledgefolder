import streamlit as st
import random

st.set_page_config(page_title='Chapter 7 Quiz - Financial Reporting Act, 2015', page_icon='📚', layout="wide")
st.title('📚 Corporate Laws & Practices Quiz')
st.subheader('Chapter 7: Financial Reporting Act, 2015')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('What does FRC stand for?', ['Financial Review Committee', 'Financial Reporting Council', 'Fiscal Regulation Council', 'Finance Reporting Company'], 1, 'The Act establishes the Financial Reporting Council.'), ('Which entity type is specifically a Public Interest Entity?', ['Every sole trader', 'Bank company', 'Every partnership', 'Every household'], 1, 'Bank companies are included in the PIE definition.'), ('How many functional divisions of the Council are listed?', ['Two', 'Three', 'Four', 'Five'], 2, 'Four divisions are listed under section 22.'), ('Which division prepares proposals for reporting and auditing standards?', ['Enforcement', 'Standard Setting', 'Finance', 'Appeals'], 1, 'The Standard Setting Division performs this role.')], 'Medium': [('An auditor of a PIE must be:', ['Only registered with RJSC', 'Enlisted with the Council', 'A company director', 'A government employee'], 1, 'Section 31 requires Council enlistment.'), ('A change in audit-firm partners must be notified to the Council within:', ['7 days', '15 days', '30 days', '60 days'], 1, 'Section 31(2) provides 15 days.'), ('The Audit Practice Review Division reviews relevant regulatory measures once every:', ['Year', 'Two years', 'Three years', 'Five years'], 2, 'The stated cycle is once every three years.'), ('A PIE directed to correct financial statements must do so within:', ['7 days', '15 days', '30 days', '90 days'], 2, 'Section 47 provides 30 days from receipt of the order.')], 'Hard': [('Maximum suspension period of an enlisted auditor stated under section 33 is:', ['Six months', 'One year', 'Two years', 'Five years'], 2, 'Suspension may not exceed two years.'), ('An appeal against a Council decision is generally filed within:', ['15 days', '30 days', '60 days', '90 days'], 1, 'Section 53 provides 30 days after being informed.'), ('Which division considers referred failures and recommends enforcement action?', ['Standards Setting', 'Financial Reporting Monitoring', 'Audit Practice Review', 'Enforcement'], 3, 'The Enforcement Division handles referred violations and recommendations.'), ("May an enlisted auditor sign another auditor's work without being satisfied and taking full responsibility?", ['Yes', 'No', 'Only for listed entities', 'Only with client consent'], 1, 'Section 34(3) prohibits this practice.')]}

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
