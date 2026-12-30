import streamlit as st
import random

st.set_page_config(page_title='Chapter 8 Quiz - Understanding the Entity and Its Environment', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 8: Understanding the Entity and Its Environment')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which standard centres on understanding the entity and assessing risk?', ['ISA 315', 'ISA 700', 'ISA 210', 'IAS 10'], 0, 'ISA 315 addresses risk identification and assessment.'), ('Which is an external source of entity information?', ['Board minutes', 'Industry publication', 'Internal audit report', 'Prior-year working papers'], 1, 'Industry publications are external sources.'), ('Which procedure helps obtain understanding?', ['Inquiry', 'Observation', 'Analytical procedures', 'All of these'], 3, 'A combination of inquiry, observation/inspection and analytics is required.'), ('Why understand the client?', ['To design appropriate risk responses', 'To manage the company', 'To guarantee success', 'To replace evidence'], 0, 'Understanding supports risk assessment and audit design.')], 'Medium': [('Which matter forms part of understanding the applicable reporting framework?', ['Revenue recognition policies', 'Employee hobbies', 'Office decoration', 'Competitor logos'], 0, 'The auditor needs to understand accounting principles and policies such as revenue recognition.'), ('For an outsourced payroll process, the auditor should understand:', ['Only the service fee', 'Nature, materiality, interaction and controls of the service', 'Only employee count', 'Nothing, because it is outsourced'], 1, 'Outsourcing does not remove audit risk and requires understanding of the service arrangement.'), ('Which is an indicator of possible non-compliance?', ['Routine payment with complete records', 'Unusual cash payments for unspecified services', 'Normal market pricing', 'Timely tax filing'], 1, 'Unusual or unsupported payments can indicate non-compliance.'), ('Understanding related parties is important mainly because:', ['They are always competitors', 'Transactions may be undisclosed or off-market', 'They cannot transact', 'They eliminate fraud risk'], 1, 'Related party relationships can create disclosure and fraud risks.')], 'Hard': [('A manufacturer imports materials with title passing before physical receipt. Which understanding is critical?', ['Website traffic', 'Contract terms, goods in transit and import costs', 'Employee holidays', 'Marketing budget only'], 1, 'Ownership, cut-off and landed cost depend on contractual and logistics details.'), ('An entity adopts a new complex revenue model. Which inherent risk factor is most evident?', ['Stability', 'Change and complexity', 'No risk', 'Only control risk'], 1, 'A new complex model increases inherent risk through change and complexity.'), ('Why can adverse media reports matter to the audit?', ['They are always reliable evidence', 'They may indicate legal, reputational, going concern or fraud risks requiring corroboration', 'They replace audit procedures', 'They require automatic resignation'], 1, 'Media reports are risk indicators that require further investigation, not automatic conclusions.'), ('A client outsources transaction processing. What evidence may help understand service controls?', ["A service auditor's controls report", 'Customer advertisements', 'Only management representations', "The client's share price"], 0, 'A service auditor report can provide evidence about design and operating effectiveness of controls.')]}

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
