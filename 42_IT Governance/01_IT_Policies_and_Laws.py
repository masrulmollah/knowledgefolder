import streamlit as st
st.set_page_config(page_title='Chapter 1 Quiz - Information Technology Policies and Laws',page_icon="🖥️",layout="wide")
st.title("🖥️ IT Governance Quiz")
st.subheader('Chapter 1: Information Technology Policies and Laws')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What is the main purpose of IT policies and procedures?', ['To provide a framework for effective and secure IT operations', 'To define sales targets', 'To organise social events', 'To design advertisements'], 0, 'The handbook states that policies, standards, and procedures provide a framework for effective, secure, and compliant IT operations.'), ('Under the ICT Act example in the handbook, which activity is treated as an offence?', ['Sending an email without a subject', 'Using a computer after 10 PM', 'Unauthorised access to or alteration of information in a system or network', 'Downloading from an authorised website'], 2, 'The sample question identifies unauthorised access or alteration as an offence.'), ('Which item is specifically listed as a reference for this syllabus area?', ['National IT Policy 2018', 'IAS 2', 'Companies Act only', 'Basel III only'], 0, 'The handbook references National IT Policy 2018.'), ('Electronic forgery includes:', ['Authorised backup', 'Unauthorised alteration of an electronic record', 'Encryption of personal data', 'Printing a report'], 1, 'The sample material identifies unauthorised alteration of an electronic record as electronic forgery.')], 'Medium': [('What is the clearest distinction between an IT policy and a procedure?', ['A policy states direction and expectations, while a procedure describes how activities are performed', 'They are identical', 'A procedure is approved only by users', 'A policy contains only technical code'], 0, 'Policies set direction; procedures translate that direction into operational steps.'), ('When assessing legal compliance, an organisation should first identify:', ['Relevant laws, regulations, and industry standards', 'The colour of its interface', "Competitors' advertisements", 'Only annual sales'], 0, 'LO1 explicitly requires identification of applicable legal, regulatory, and industry requirements.'), ('Why should IT standards support policies?', ['They convert broad expectations into consistent mandatory requirements', 'They replace laws', 'They allow every team to choose conflicting controls', 'They apply only to marketing'], 0, 'Standards make policy expectations consistent and actionable.'), ('An employee manipulates data presentation to mislead users. Which concern is most direct?', ['An ethical and social issue in information systems', 'Only hardware capacity', 'Only network speed', 'A marketing issue'], 0, 'LO1 covers ethical and social impacts of information systems.')], 'Hard': [('A business has a strong security policy but no procedures, ownership, or monitoring. What is the main weakness?', ['The policy may not be implemented or enforced effectively', 'The policy is automatically sufficient', 'Only the IT budget matters', 'No compliance risk exists'], 0, 'Governance requires implementation, responsibility, and monitoring, not a document alone.'), ('A new law conflicts with an old internal standard. Which should drive the update?', ['The applicable law, followed by revision of policy, standards, and procedures', 'The old standard', 'User preference', 'Marketing practice'], 0, 'Internal governance documents should align with applicable external requirements.'), ('Which control best supports evidence of policy compliance?', ['Documented approvals, access logs, monitoring, and exception records', 'An unsigned policy', 'A verbal reminder only', 'A larger server'], 0, 'Evidence should demonstrate that requirements were implemented and monitored.'), ('A company collects more personal data than needed and retains it indefinitely. What should governance address?', ['Purpose limitation, access, retention, security, and compliance', 'Only storage cost', 'Only user-interface design', 'Only sales conversion'], 0, 'Ethical, privacy, and legal governance should cover how information is collected, used, protected, and retained.')]}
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
