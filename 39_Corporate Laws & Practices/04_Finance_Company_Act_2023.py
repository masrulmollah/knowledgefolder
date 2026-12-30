import streamlit as st
import random

st.set_page_config(page_title='Chapter 4 Quiz - The Finance Company Act, 2023', page_icon='💳', layout="wide")
st.title('💳 Corporate Laws & Practices Quiz')
st.subheader('Chapter 4: The Finance Company Act, 2023')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which authority licenses finance companies?', ['FRC', 'Bangladesh Bank', 'BSEC only', 'Ministry of Commerce'], 1, 'Bangladesh Bank grants licenses under section 4.'), ('A finance company may accept deposits repayable by demand cheque.', ['True', 'False', 'Only from companies', 'Only below Tk 1 lakh'], 1, 'Section 24 prohibits deposits payable by demand cheque, draft, debit card or depositor order.'), ('Maximum number of directors is:', ['10', '12', '15', '20'], 2, 'Section 14 sets a maximum of 15 directors.'), ('Minimum independent directors are:', ['One', 'Two', 'Three', 'Five'], 1, 'At least two independent directors are required.')], 'Medium': [('Maximum shareholding by a person, related parties or same family is:', ['5%', '10%', '15%', '25%'], 2, 'Section 10 sets a 15% maximum.'), ('Maximum capital-market investment is what percentage of paid-up capital and reserves?', ['10%', '15%', '25%', '30%'], 2, 'Section 26 sets the limit at 25%.'), ("A finance company director's term is:", ['1 year', '2 years', '3 years', '5 years'], 2, 'Section 16 provides a three-year term.'), ('Maximum consecutive tenure is:', ['6 years', '9 years', '12 years', '15 years'], 1, 'A director may serve up to three consecutive terms or nine years.')], 'Hard': [('A finance company may hold immovable property in aggregate up to what percentage of paid-up capital and reserves?', ['10%', '15%', '25%', '50%'], 2, 'Section 28 states a 25% aggregate limit.'), ('A natural-person deposit in a single name is capped in the workbook at:', ['Tk 10 lakh', 'Tk 25 lakh', 'Tk 50 lakh', 'Tk 1 crore'], 2, 'Section 24 states a maximum of Tk 50 lakh in a single name.'), ('An unclaimed deposit remains unclaimed for 10 years. What is the first stated action?', ['Forfeit immediately', "Send three months' notice to the depositor and nominee addresses", 'Pay directors', 'Write off to profit'], 1, 'Section 62 requires notice allowing three months before remittance steps.'), ('Can a licensed finance company voluntarily wind up without Bangladesh Bank certification of full creditor payment capacity?', ['Yes', 'No', 'Only by Board vote', 'Only after audit'], 1, "Section 53 requires Bangladesh Bank's written certification.")]}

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
