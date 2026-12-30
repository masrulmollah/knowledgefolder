import streamlit as st
import random

st.set_page_config(page_title='Chapter 7 Quiz - Planning', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 7: Planning')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which standard addresses audit planning?', ['ISA 300', 'ISA 700', 'ISA 550', 'ISQM 2'], 0, 'ISA 300 addresses planning an audit.'), ('The overall audit strategy is generally:', ['More detailed than every procedure', 'High-level and directional', 'Prepared after completion', 'Optional'], 1, 'The strategy sets the high-level scope, timing and direction.'), ('Materiality may arise from:', ['Value only', 'Nature only', 'Value or nature', 'Client preference only'], 2, 'An item can be material quantitatively or qualitatively.'), ('Analytical procedures at planning help identify:', ['Only confirmed fraud', 'Unexpected relationships and risk areas', 'The final opinion automatically', 'All control deficiencies'], 1, 'Planning analytics highlight unusual trends and potential risks.')], 'Medium': [('Performance materiality is set:', ['Above overall materiality', 'Below overall materiality', 'Equal to revenue', 'By management'], 1, 'It is set below overall materiality to reduce aggregation risk.'), ('Why must a standard audit pack be customised?', ['To change auditing standards', 'To address client-specific risks', 'To reduce documentation', 'To avoid planning'], 1, 'Generic packs may miss risks unique to the entity.'), ('Which is a limitation of analytical procedures?', ['They compare data', 'They require business understanding and reliable data', 'They can use budgets', 'They show trends'], 1, 'Without reliable data and understanding, results may be misleading.'), ('Which is a financial going concern indicator?', ['Strong positive cash flows', 'Repeated operating losses and overdue liabilities', 'New staff uniforms', 'Stable financing'], 1, 'Losses and inability to pay debts are common going concern indicators.')], 'Hard': [('Revenue rises sharply in the final month and management bonuses depend on profit. Which planned response is most appropriate?', ['Reduce testing', 'Focus on revenue cut-off, unusual journals and incentives', 'Ignore because growth is positive', 'Increase materiality'], 1, 'The incentive and unusual increase raise fraud and cut-off risks.'), ('Why should planning be updated during the audit?', ['It is prohibited', 'New evidence may change risks and required procedures', 'Only to reduce fees', 'Only if management asks'], 1, 'The strategy and plan are living documents responsive to new information.'), ('A company uses cloud-based accounting. Which planning issue is most relevant?', ['Only the subscription price', 'Understanding service-provider controls and data access/security risks', 'No audit impact', 'Only office location'], 1, 'Cloud use affects control, evidence availability, security and service-organisation risks.'), ("Management's going concern assessment covers nine months from approval. The auditor should:", ['Accept it automatically', 'Ask management to extend it to at least the required period', "Prepare management's assessment", 'Ignore going concern'], 1, 'The auditor should request an assessment covering at least the required period.')]}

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
