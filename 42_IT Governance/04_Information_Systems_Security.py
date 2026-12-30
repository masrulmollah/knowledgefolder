import streamlit as st
st.set_page_config(page_title='Chapter 4 Quiz - Information Systems Security',page_icon="🖥️",layout="wide")
st.title("🖥️ IT Governance Quiz")
st.subheader('Chapter 4: Information Systems Security')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What is the primary benefit of strong user authentication?', ['Preventing unauthorised access to systems and data', 'Reducing advertising costs', 'Increasing hardware speed', 'Improving logo quality'], 0, "The handbook's sample question identifies prevention of unauthorised access."), ('What is the main function of data classification?', ['Categorising data by sensitivity and impact if disclosed or altered', 'Treating all data identically', 'Deleting old files automatically', 'Monitoring processor speed'], 0, 'The sample material defines classification by sensitivity and impact.'), ('What is the main role of encryption?', ['Converting plaintext into coded form to prevent unauthorised access', 'Compressing every file', 'Increasing sales', 'Replacing backups'], 0, 'The handbook explains encryption as converting plaintext to coded form.'), ('A firewall is commonly considered which type of control?', ['Preventive', 'Detective only', 'Corrective only', 'No control'], 0, 'The sample question categorises a firewall as a preventive control.')], 'Medium': [('What is the primary purpose of an intrusion detection system?', ['Detect unauthorised access to or from a network', 'Repair all systems automatically', 'Perform payroll', 'Create backups only'], 0, 'The handbook states that an IDS detects unauthorised network activity.'), ('Access control should ensure that users receive:', ['Only the rights necessary for their job roles', 'Unlimited access', 'Access based only on seniority', 'Shared administrator accounts'], 0, 'The sample question describes role-necessary access.'), ('A comprehensive disaster recovery plan normally includes:', ['Backup, restoration, roles, facilities, testing, and recovery procedures', 'Sales forecasts', 'Product designs', 'Only contact names'], 0, 'The handbook explicitly mentions backup and restoration procedures; a usable DRP also governs recovery responsibilities and testing.'), ('Vulnerability management primarily involves:', ['Identifying, assessing, prioritising, and mitigating weaknesses', 'Reducing marketing cost', 'Designing interfaces', 'Increasing headcount'], 0, 'The sample material identifies these security activities.')], 'Hard': [('Employees repeatedly click phishing links despite technical controls. Which response is strongest?', ['Ongoing security awareness, simulated testing, reporting channels, and targeted remediation', 'Buy faster servers', 'Disable all email permanently', 'Increase the sales budget'], 0, 'The handbook specifically identifies ongoing awareness and training as effective against human error.'), ('Sensitive data is encrypted at rest but sent unencrypted. Which objective remains exposed?', ['Confidentiality and integrity during transmission', 'Physical safety only', 'Marketing performance', 'Processor capacity'], 0, 'LO4 requires understanding encryption for data both at rest and in transit.'), ('A data centre has access controls but no fire detection or backup power. What is the main weakness?', ['Physical and environmental safeguards are incomplete', 'Logical access is unnecessary', 'The risk belongs only to finance', 'Encryption solves the issue'], 0, 'LO4 requires evaluation of physical and environmental controls.'), ('An incident response plan exists but has never been tested. What is the best assessment?', ['Its effectiveness and readiness are unproven', 'It is automatically effective', 'Testing would weaken security', 'Only the policy title matters'], 0, 'Security arrangements require implementation, maintenance, monitoring, reporting, and practical validation.')]}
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
