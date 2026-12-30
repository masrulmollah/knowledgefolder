import streamlit as st
import random

st.set_page_config(page_title='Chapter 10 Quiz - Audit Approach', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 10: Audit Approach')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which is a source of audit confidence?', ['Tests of controls', 'Tests of details', 'Analytical procedures', 'All of these'], 3, 'Audit confidence can come from all three sources.'), ('Must substantive procedures be performed on material items?', ['Yes', 'No', 'Only for listed entities', 'Only if controls fail'], 0, 'Substantive procedures are required for material classes, balances and disclosures.'), ('Who retains responsibility for the group audit opinion?', ['Component auditor only', 'Group engagement partner', 'Client management', 'Internal audit'], 1, 'The group engagement partner is responsible for the group opinion.'), ("An auditor's expert provides expertise in:", ['Accounting and auditing only', 'A field other than accounting or auditing', 'Client management', 'Share trading'], 1, 'Experts contribute specialist knowledge outside accounting and auditing.')], 'Medium': [('When may the external auditor use internal audit work?', ['Whenever cheaper', 'After evaluating objectivity, competence and systematic approach', 'Without review', 'To transfer opinion responsibility'], 1, 'Use depends on a structured evaluation of the internal audit function and work.'), ('Which procedure is suited to a large volume of predictable transactions?', ['Analytical procedures', 'Legal confirmation only', 'Physical inspection only', 'No evidence'], 0, 'Analytical procedures can be effective for predictable populations.'), ('If controls testing is unsatisfactory, the auditor should generally:', ['Reduce substantive work', 'Increase substantive procedures', 'Issue an opinion immediately', 'Ignore the result'], 1, 'Failed controls require a stronger substantive response.'), ('Which is a use of audit data analytics?', ['Identifying unusual journals', 'Analysing complete populations', 'Reperforming calculations', 'All of these'], 3, 'Analytics can support each of these procedures.')], 'Hard': [('An internal audit function reports to the CFO, has operational duties, and lacks documentation. What is the best conclusion?', ['Full reliance is appropriate', 'Use is likely restricted or inappropriate due to objectivity and quality concerns', 'External audit responsibility transfers', 'No need for evaluation'], 1, 'Conflicting duties and weak documentation undermine objectivity and a systematic approach.'), ('Which response best addresses a high-risk accounting estimate?', ["Accept management's point estimate", "Obtain evidence from subsequent events, test management's process, or develop an auditor's point estimate/range", 'Use inquiry only', 'Ignore estimation uncertainty'], 1, 'ISA 540 provides these principal response approaches.'), ('A component auditor is not independent under group requirements. The group team should:', ['Rely on the work anyway', "Obtain sufficient evidence without using that component auditor's work", 'Mention the auditor and transfer responsibility', 'Reduce scope'], 1, 'Independence is essential before using component-auditor work.'), ('Why can testing 100% of transactions with analytics still be insufficient?', ['Sampling is compulsory', 'Data quality, interpretation and professional judgement remain critical', 'Analytics cannot compute', 'It eliminates anomalies'], 1, 'Complete-population testing does not resolve poor data, methodology or judgement risks.')]}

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
