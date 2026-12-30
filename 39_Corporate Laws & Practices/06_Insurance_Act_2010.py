import streamlit as st
import random

st.set_page_config(page_title='Chapter 6 Quiz - The Insurance Act, 2010', page_icon='🛡️', layout="wide")
st.title('🛡️ Corporate Laws & Practices Quiz')
st.subheader('Chapter 6: The Insurance Act, 2010')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('The Act classifies insurance business into:', ['One class', 'Life and non-life', 'Marine only', 'Four classes'], 1, 'Section 5 identifies life and non-life insurance.'), ('Who issues the registration certificate for insurance business?', ['Bangladesh Bank', 'Insurance controlling authority', 'FRC', 'RJSC only'], 1, 'Registration is obtained from the insurance controlling authority.'), ('A registration certificate is renewed:', ['Monthly', 'Annually', 'Every three years', 'Never'], 1, 'Section 11 provides annual renewal.'), ('Solvency margin is best described as:', ['Sales commission', 'Required reserve asset maintained by an insurer', 'Policy discount', 'Tax expense'], 1, 'The workbook defines it as the determined reserve asset.')], 'Medium': [('Minimum paid-up capital for a Bangladesh-incorporated life insurer is:', ['Tk 10 crore', 'Tk 20 crore', 'Tk 30 crore', 'Tk 40 crore'], 2, 'The workbook states Tk 30 crore.'), ('Minimum paid-up capital for a Bangladesh-incorporated non-life insurer is:', ['Tk 20 crore', 'Tk 30 crore', 'Tk 40 crore', 'Tk 50 crore'], 2, 'The workbook states Tk 40 crore.'), ('Who attests solvency-margin information for a life insurer?', ['Company secretary', 'Actuary', 'Broker', 'Agent'], 1, 'Life-insurer solvency information is attested by an actuary.'), ('A life-policy nomination is automatically cancelled by:', ['Premium payment', 'Transfer or assignment, subject to the stated insurer-loan exception', 'Renewal', 'Change of address'], 1, 'Section 57 states the effect of transfer or assignment.')], 'Hard': [('Standard maximum first-year life insurance agent commission is:', ['5%', '10%', '35%', '45% in all cases'], 2, 'Section 58 states 35%, with a separate early-business proviso.'), ('For a new life scheme, documents are submitted to the authority at least:', ['7 days before', '15 days before', '30 days before', '90 days before'], 2, 'The stated period is not less than 30 days.'), ('If solvency margin is deficient, the work plan must make good the shortfall within a maximum of:', ['One month', 'Three months', 'Six months', 'One year'], 1, "Section 43 specifies a maximum of three months from the authority's order."), ('Surrender value in the workbook example is calculated broadly as:', ['Premium paid plus interest', 'Premium paid divided by premium payable, multiplied by sum insured', 'Sum insured minus one premium', 'Twice premiums paid'], 1, 'The example applies that fraction to the sum insured.')]}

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
