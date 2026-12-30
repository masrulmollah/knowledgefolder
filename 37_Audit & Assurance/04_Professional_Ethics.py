import streamlit as st
import random

st.set_page_config(page_title='Chapter 4 Quiz - Professional Ethics', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 4: Professional Ethics')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which is a fundamental ethical principle?', ['Profit maximisation', 'Integrity', 'Client retention', 'Advocacy'], 1, 'Integrity is a fundamental principle.'), ('A self-review threat arises when:', ['The auditor audits work previously performed by the firm', 'The client pays a fee', 'The auditor changes office', 'The audit is planned'], 0, "Reviewing one's own prior work creates a self-review threat."), ('Confidential information should normally be:', ['Shared with friends', 'Protected from unauthorised disclosure', 'Posted online', 'Used for personal advantage'], 1, 'Confidential information must be protected.'), ('An intimidation threat may arise when:', ['A client threatens to remove the auditor over a proposed modification', 'Staff attend training', 'The audit team rotates', 'A fee is paid on time'], 0, 'Threats or pressure that influence judgement create intimidation risk.')], 'Medium': [('Which safeguard best addresses a self-review threat from account preparation?', ['Same person prepares and audits', 'Separate teams and independent review', 'Lower fee', 'No documentation'], 1, 'Separate personnel and independent review reduce self-review risk.'), ('When may confidential information be disclosed?', ['Whenever useful', 'When required or permitted by law, properly authorised, or supported by a professional duty/right', 'To win new clients', 'For social media discussion'], 1, 'Disclosure is limited to authorised legal and professional circumstances.'), ("An auditor acts as the client's advocate in litigation. Which threat is most direct?", ['Familiarity', 'Advocacy', 'Self-review', 'No threat'], 1, "Promoting a client's position creates an advocacy threat."), ('A long association with a client may create:', ['Familiarity threat', 'Only detection risk', 'No issue', 'A reporting framework'], 0, 'Long association can impair scepticism and create familiarity.')], 'Hard': [('Two clients compete for the same tender and the firm advises both. The primary concern is:', ['Inventory valuation', 'Conflict of interest and confidentiality', 'Going concern only', 'Materiality only'], 1, "The firm must manage conflicts and protect each client's confidential information."), ('Which response is strongest when an ethical threat cannot be reduced to an acceptable level?', ['Document and ignore', 'Decline or cease the engagement', 'Ask for a larger fee', 'Reduce testing'], 1, 'If safeguards are insufficient, the firm should not act or should cease acting.'), ('An audit client offers valuable event tickets to the engagement team. The key concern is:', ['Only tax treatment', 'Self-interest and perceived impairment of independence', 'Audit sampling', 'Revenue recognition'], 1, 'Significant gifts or hospitality threaten, or appear to threaten, independence.'), ("Which test supports evaluation of a conflict involving the accountant's own interest?", ['Whether management approves', 'Whether an objective, reasonable and informed observer would perceive objectivity as impaired', 'Whether the amount is below materiality', 'Whether the audit is complete'], 1, 'The reasonable and informed third-party test is central to evaluating ethical threats.')]}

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
