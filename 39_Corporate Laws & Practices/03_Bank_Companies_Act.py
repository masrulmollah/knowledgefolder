import streamlit as st
import random

st.set_page_config(page_title='Chapter 3 Quiz - The Bank Companies Act, 1991 (Amended up to 2023)', page_icon='🏦', layout="wide")
st.title('🏦 Corporate Laws & Practices Quiz')
st.subheader('Chapter 3: The Bank Companies Act, 1991 (Amended up to 2023)')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Who licenses banking companies in Bangladesh?', ['BSEC', 'Bangladesh Bank', 'FRC', 'RJSC only'], 1, 'A banking company needs a license issued by Bangladesh Bank.'), ('What word must a company carrying on banking business use in its name?', ['Finance', 'Trust', 'Bank or a derivative', 'Capital'], 2, 'Section 8 requires use of the word bank or a derivative.'), ('A bank may create a floating charge without Bangladesh Bank certification.', ['True', 'False', 'Only if private', 'Only if listed'], 1, 'A floating charge requires Bangladesh Bank certification.'), ('What are the four loan categories stated in the circular?', ['Retail, SME, corporate, public', 'Continuous, demand, fixed term, short-term agricultural and micro-credit', 'Secured, unsecured, soft, hard', 'Local, foreign, public, private'], 1, 'Those are the four classification categories.')], 'Medium': [('Maximum share ownership by a person, institution, company or same family is:', ['5%', '10%', '15%', '20%'], 1, 'Section 14A sets the maximum at 10%.'), ("A bank company may hold shares in another company up to what percentage of the investee's paid-up capital under section 26A?", ['5%', '10%', '20%', '25%'], 1, 'The stated investee-company limit is 10%.'), ('A continuous loan overdue for 6 months but less than 9 months is:', ['Standard', 'SMA', 'Doubtful', 'Bad/Loss'], 2, 'The classification is Doubtful for that overdue band.'), ('Specific provision for a Bad/Loss continuous, demand or fixed-term loan is:', ['20%', '50%', '75%', '100%'], 3, 'The stated specific provision rate is 100%.')], 'Hard': [('A bank director may serve continuously for a maximum of:', ['6 years', '9 years', '12 years', '15 years'], 2, 'Section 15AA states a maximum consecutive period of 12 years.'), ('Without Bangladesh Bank approval, a substantial shareholder threshold is more than:', ['1%', '5%', '10%', '20%'], 1, 'Section 14B defines substantial shareholding as more than 5%.'), ('If capital is below the required level, may a bank declare dividend?', ['Yes, any amount', 'Yes, stock only', 'No', 'Only with auditor approval'], 2, 'The workbook states no cash or bonus dividend may be declared with a capital shortfall.'), ('A bank refuses a lawful demand at an office or branch. When may it be deemed unable to pay its debts?', ['Immediately', 'After two working days', 'After 30 days', 'After one year'], 1, 'Section 65 treats refusal to meet the demand within two working days as an inability indicator.')]}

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
