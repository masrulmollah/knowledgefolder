import streamlit as st
st.set_page_config(page_title='Chapter 5 Quiz - Information Systems Auditing',page_icon="🖥️",layout="wide")
st.title("🖥️ IT Governance Quiz")
st.subheader('Chapter 5: Information Systems Auditing')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What is the primary purpose of an information systems audit?', ['To review and evaluate the adequacy and effectiveness of information systems', 'To enhance system speed only', 'To design all new systems', 'To train all IT staff'], 0, "This answer is stated in the handbook's sample questions."), ('What is audit evidence?', ['Information supporting audit findings and conclusions', 'Suggestions for a future system only', "The organisation's marketing plan", 'Only annual financial statements'], 0, 'The handbook defines audit evidence as information supporting findings and conclusions.'), ('In which phase are audit frequency, nature, and scope planned?', ['Planning phase', 'Execution phase', 'Reporting phase', 'Follow-up phase'], 0, 'The sample material places these decisions in planning.'), ('What is the purpose of audit follow-up?', ['To verify whether agreed recommendations were implemented', 'To train new auditors', 'To design a new audit process', 'To prepare payroll'], 0, 'The handbook states that follow-up verifies management action.')], 'Medium': [('A risk-based IS audit strategy should prioritise:', ['Key areas according to risk and significance', 'Every area equally regardless of risk', 'Only financial statements', 'Only recently purchased hardware'], 0, 'LO5 requires a risk-based strategy ensuring key risk areas are audited.'), ('Which technique can gather evidence automatically from systems?', ['Automated data analysis tools', 'Physical counting only', 'Interviews only', 'Manual observation only'], 0, 'The handbook identifies automated analysis tools for system-derived evidence.'), ('What should an IT auditor do when a significant risk is identified?', ['Communicate it promptly to appropriate management and stakeholders', 'Ignore it unless financial', 'Wait indefinitely', 'Transfer it personally'], 0, 'The sample material requires prompt reporting to management.'), ('A compliance audit primarily evaluates:', ['Adherence to laws, regulations, and policies', 'Sales growth', 'Product design', 'Network speed only'], 0, "The handbook's sample question identifies compliance with requirements as the focus.")], 'Hard': [('Management designed the control being audited, and the auditor previously implemented it. What is the main concern?', ['Auditor independence and objectivity may be impaired', 'Evidence becomes unnecessary', 'The control is automatically effective', 'No disclosure is needed'], 0, 'An auditor should remain objective and avoid auditing their own work without safeguards.'), ('An audit finding has strong evidence but no agreed owner or target action. What is missing?', ['Actionable recommendation, accountability, and follow-up basis', 'More screenshots only', 'A larger sample automatically', 'A new audit objective'], 0, 'Audit communication should promote change and enable timely follow-up.'), ('A general control failure affects many applications. What should the auditor consider?', ['Pervasive impact on reliance, scope, and additional procedures', 'Only one transaction', 'No impact if applications are different', 'Only physical security'], 0, 'Weak general controls can affect numerous systems and the reliability of application controls.'), ('Management accepts a high-risk finding but repeatedly delays remediation. What should follow-up address?', ['Escalation, residual risk, accepted accountability, and revised action status', 'Closing the finding automatically', 'Deleting evidence', 'Ignoring governance'], 0, 'LO5 requires determining whether appropriate actions have been taken in a timely manner.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="difficulty")
questions=QUESTION_BANK[level]
if st.session_state.get("active_level")!=level:
    st.session_state.active_level=level
    st.session_state.submitted=False
    st.session_state.pop("saved_answers",None)
c1,c2,c3=st.columns(3)
c1.metric("Questions",len(questions));c2.metric("Level",level);c3.metric("Pass mark","70%")
st.progress({"Easy":0.33,"Medium":0.66,"Hard":1.0}[level])
with st.form("quiz_"+level):
    answers=[]
    for i,(prompt,options,correct,explanation) in enumerate(questions,1):
        st.markdown(f"### {i}. {prompt}")
        answers.append(st.radio("Select one answer",options,index=None,key=f"{level}_q{i}"))
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted:
    st.session_state.submitted=True
    st.session_state.saved_level=level
    st.session_state.saved_answers=answers
if st.session_state.get("submitted") and st.session_state.get("saved_level")==level:
    saved=st.session_state.saved_answers
    score=sum(1 for ans,q in zip(saved,questions) if ans==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.divider();st.markdown("## Results")
    a,b,c=st.columns(3)
    a.metric("Score",f"{score}/{len(questions)}");b.metric("Percentage",f"{pct}%");c.metric("Status","Pass" if pct>=70 else "Review & retry")
    if pct>=70:st.success("Well done. You reached the pass mark.")
    else:st.warning("Review the explanations and retry this level.")
    for i,(ans,q) in enumerate(zip(saved,questions),1):
        right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if ans==right else 'Review'}",expanded=ans!=right):
            st.write("Your answer:",ans or "Not answered");st.write("Correct answer:",right);st.info(q[3])
if st.button("Reset current level",use_container_width=True):
    for i in range(1,len(questions)+1):st.session_state.pop(f"{level}_q{i}",None)
    st.session_state.submitted=False;st.session_state.pop("saved_answers",None);st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB IT Governance handbook.")
