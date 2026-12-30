import streamlit as st
import random

st.set_page_config(page_title='Chapter 1 Quiz - The Companies Act 1994 and Secretarial Practices', page_icon='⚖️', layout="wide")
st.title('⚖️ Corporate Laws & Practices Quiz')
st.subheader('Chapter 1: The Companies Act 1994 and Secretarial Practices')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which principle means a company is distinct from its members?', ['Separate legal entity', 'Ultra vires', 'Indoor management', 'Constructive notice'], 0, 'A registered company has a legal identity separate from its members.'), ('What is the maximum number of members of a private company stated in the workbook?', ['20', '50', '100', 'Unlimited'], 1, 'A private company limits its members to 50, excluding specified employee-members.'), ('Which document is conclusive evidence that a company has been incorporated?', ['Prospectus', 'Certificate of incorporation', 'Share certificate', 'Annual return'], 1, 'The certificate of incorporation is conclusive evidence of registration.'), ('Who collectively form the Board of Directors?', ['Auditors', 'Directors', 'Creditors', 'Employees'], 1, 'The directors of a company collectively form its Board of Directors.')], 'Medium': [('A public company and a private subsidiary of a public company must have at least how many directors?', ['One', 'Two', 'Three', 'Five'], 2, 'Section 90(1) requires at least three directors.'), ('How often must the Board meet under section 96?', ['Monthly', 'At least once every three months and four times yearly', 'Twice yearly', 'Only before AGM'], 1, 'The Board must meet at least once every three months and at least four times each year.'), ('Within how many days after allotment must a Return of Allotment be filed?', ['15', '21', '30', '60'], 3, 'Form XV is filed within 60 days after allotment under section 151.'), ('What resolution is generally required to alter articles of association?', ['Board resolution', 'Ordinary resolution', 'Special resolution', 'Circular resolution'], 2, 'Section 20 requires a special resolution to alter or add to the articles.')], 'Hard': [('A company changes its name. What happens to existing rights and obligations?', ['They end', 'They transfer to directors', 'They remain unaffected', 'Court approval is always required'], 2, 'A name change does not alter rights, obligations, or legal proceedings.'), ('If a Board falls below quorum, what may continuing directors do under Regulation 90?', ['Conduct all business', 'Only increase directors to quorum or summon a general meeting', 'Declare dividend', 'Borrow without limit'], 1, 'Their power is limited to restoring quorum or summoning a general meeting.'), ('A prospectus containing an untrue statement leads to liability primarily for whom?', ['Only secondary-market buyers', 'Persons authorising its issue, subject to stated defences', 'Only the Registrar', 'All employees'], 1, 'Section 146 addresses persons who authorised the issue, subject to listed defences.'), ('Which statement best describes lifting the corporate veil?', ['Ending the company automatically', 'Ignoring separate personality exceptionally to identify persons behind the company', 'Changing the company name', 'Converting debt to equity'], 1, 'Lifting the veil is an exceptional disregard of separate legal personality.')]}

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
