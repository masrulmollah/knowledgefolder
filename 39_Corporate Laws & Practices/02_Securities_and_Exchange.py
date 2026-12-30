import streamlit as st
import random

st.set_page_config(page_title='Chapter 2 Quiz - Laws Relating to the Securities and Exchange', page_icon='📈', layout="wide")
st.title('📈 Corporate Laws & Practices Quiz')
st.subheader('Chapter 2: Laws Relating to the Securities and Exchange')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Under the Corporate Governance Code, Board size must be between:', ['2 and 10', '3 and 15', '5 and 20', '10 and 30'], 2, 'The Code requires not fewer than 5 and not more than 20 directors.'), ('Which two Board subcommittees are expressly required?', ['Tax and IT', 'Audit and Nomination & Remuneration', 'Sales and Procurement', 'Risk and Treasury only'], 1, 'The Board must have an Audit Committee and an NRC.'), ('Who must chair the Audit Committee?', ['CEO', 'CFO', 'Independent director', 'Statutory auditor'], 2, 'The Audit Committee chairperson must be an independent director.'), ('How many members must the Audit Committee have at minimum?', ['Two', 'Three', 'Four', 'Five'], 1, 'The Audit Committee must comprise at least three members.')], 'Medium': [('Independent directors must be at least:', ['One director only', 'Two or one-fifth of the Board, whichever is higher', 'Half the Board', 'One-third only'], 1, 'The amended Code requires at least two or one-fifth, whichever is higher.'), ('How many regular Audit Committee meetings are required per financial year?', ['One', 'Two', 'Three', 'Four'], 3, 'The Audit Committee conducts at least four meetings in a financial year.'), ('Under book building, the general public issue price is normally:', ['10% above cut-off', 'At cut-off', '10% discount from cut-off', 'At par only'], 2, 'The public price is fixed at a 10% discount, at nearest integer, from cut-off.'), ('The rights share ratio may not exceed:', ['One for one', 'Two for one', 'Five for each existing share', 'Ten for one'], 2, 'The Rights Issue Rules cap the proposed rights shares at five per existing share.')], 'Hard': [('For book-building bidding, how long is electronic bidding open?', ['24 hours', '48 hours', '72 hours', '7 days'], 2, 'Eligible-investor bidding remains open for 72 hours round the clock.'), ('Which service may not be provided by the statutory auditor under the Code?', ['Statutory audit', 'Bookkeeping for the audit client', 'Audit opinion', 'Attendance at AGM'], 1, 'Bookkeeping and specified conflicting non-audit services are prohibited.'), ('When must an applicant file a rights issue application after shareholder approval?', ['7 calendar days', '15 working days', '30 days', '60 days'], 1, 'The application is filed within 15 working days of shareholder approval.'), ('If the Audit Committee reports a material matter repeatedly and rectification is ignored, reporting to the Commission occurs after:', ['One report only', 'Three reports or six months from first report, whichever is earlier', 'One year only', 'AGM approval'], 1, 'The threshold is three reports or six months from first reporting, whichever is earlier.')]}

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
