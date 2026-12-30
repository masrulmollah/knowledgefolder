import streamlit as st
import random

st.set_page_config(page_title='Chapter 3 Quiz - Professional Standards', page_icon="🧭", layout="wide")
st.title("🧭 Audit & Assurance Quiz")
st.subheader('Chapter 3: Professional Standards')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")

QUESTION_BANK = {'Easy': [('Which body develops International Standards on Auditing?', ['IAASB', 'IASB', 'Management', 'Stock exchange'], 0, 'The IAASB develops ISAs.'), ('Why are common auditing standards important?', ['They eliminate judgement', 'They support consistent quality and comparability', 'They guarantee profit', 'They replace ethics'], 1, 'Common standards promote consistency, quality and comparability.'), ('Professional scepticism includes:', ['Assuming management is dishonest', 'A questioning mind and critical assessment of evidence', 'Accepting all explanations', 'Avoiding judgement'], 1, 'Professional scepticism means questioning and critically assessing evidence.'), ('Big data generally refers to:', ['Only financial statements', 'Large or complex datasets', 'Paper files', 'Small samples only'], 1, 'Big data comprises large or complex datasets.')], 'Medium': [('Do ISAs override conflicting local law?', ['Always', 'No, local law remains applicable', 'Only for listed entities', 'Only with client consent'], 1, 'ISAs do not override local law or regulation.'), ('Which engagement standard applies to reviews of historical financial information?', ['ISRE', 'ISAE only', 'IFRS', 'IAS'], 0, 'ISREs apply to review engagements involving historical financial information.'), ('Assurance on internal controls may address:', ['Only the design', 'Only the operation', 'Design, operation, or both', 'Only financial statement presentation'], 2, 'An engagement may cover design, operation, or both.'), ('What is a major audit opportunity from data analytics?', ['Removing the need for judgement', 'Testing large or complete populations and identifying anomalies', 'Eliminating evidence requirements', 'Replacing professional standards'], 1, 'Analytics can examine large populations and identify patterns or anomalies.')], 'Hard': [('An auditor departs from an ISA in exceptional circumstances. What is essential?', ['Client approval only', 'Documenting the justification for departure', 'No action', 'Public announcement'], 1, "The auditor must document why departure was necessary to achieve the procedure's purpose."), ('Which statement best captures harmonisation?', ['All countries use identical company law', 'Aligning auditing standards to improve global comparability', 'Eliminating local regulation', 'Replacing auditing with analytics'], 1, 'Harmonisation aligns standards and practices while respecting local requirements.'), ('Why may assurance over the identification of all business risks provide less than a high level of assurance?', ['Risks are never documented', 'There may be no universally recognised criteria and significant judgement is involved', 'Auditors cannot discuss risks', 'Controls are irrelevant'], 1, 'Risk identification can involve judgement and lack universally accepted criteria.'), ('How should an auditor use an anomaly identified by AI or analytics?', ['Treat it automatically as fraud', 'Use it as a starting point for further investigation and evidence', 'Ignore it', 'Modify the opinion immediately'], 1, 'Automated results require investigation and professional judgement.')]}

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
