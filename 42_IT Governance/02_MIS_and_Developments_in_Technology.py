import streamlit as st
st.set_page_config(page_title='Chapter 2 Quiz - Management Information Systems and Developments in Technology',page_icon="🖥️",layout="wide")
st.title("🖥️ IT Governance Quiz")
st.subheader('Chapter 2: Management Information Systems and Developments in Technology')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Which system supports semi-structured managerial decisions using data and models?', ['Decision support system', 'Payroll register', 'Firewall', 'Source document'], 0, 'A DSS supports managerial decision-making beyond routine reporting.'), ('What is the primary function of a knowledge base in an expert system?', ['To store rules and facts used to make decisions', 'To manage payroll', 'To encrypt every file', 'To replace all databases'], 0, "The handbook's sample question states that the knowledge base stores expert knowledge as rules and facts."), ('Cloud technologies provide environments that are:', ['Highly scalable and resilient and can be used remotely', 'Only local and fixed', 'Restricted to paper records', 'Unable to support organisations'], 0, 'LO2 describes cloud technologies as distributed, scalable, resilient, and remotely usable.'), ('OLAP mainly helps managers to:', ['Analyse data across multiple dimensions', 'Repair hardware', 'Draft legal contracts', 'Replace access controls'], 0, 'The syllabus requires understanding how online analytical processing meets managerial information needs.')], 'Medium': [('How does a DSS differ from a traditional MIS?', ['A DSS supports interactive analysis and less-structured decisions, while MIS often provides routine reports', 'A DSS is only an email tool', 'MIS never uses data', 'There is no difference'], 0, 'LO2 explicitly requires explaining the DSS concept and its difference from traditional MIS.'), ('An executive needs a concise view of critical trends and exceptions. Which system is most suitable?', ['Executive information system', 'Transaction processing system only', 'Antivirus', 'Compiler'], 0, 'An EIS supports senior management with summarised, decision-focused information.'), ('Which technology can model approximate rather than binary reasoning?', ['Fuzzy logic', 'Barcode printing', 'Word processing', 'Backup tape'], 0, 'The syllabus lists fuzzy logic among intelligent technologies used in business.'), ('Which is the strongest benefit of an enterprise information portal?', ['Integrated access to relevant organisational information and tools', 'Automatic elimination of risk', 'Replacement of all controls', 'Only faster typing'], 0, 'Enterprise portals support access to information needed by managers and professionals.')], 'Hard': [('A credit model is fast but trained on biased historical data. What is the strongest governance response?', ['Validate data, test bias and accuracy, retain oversight, and monitor outcomes', 'Deploy without review', 'Remove all human judgement', 'Assume algorithms are neutral'], 0, 'Technology outputs require validation and professional judgement.'), ('A firm moves a critical system to the cloud. Which concern is most important?', ['Scalability and resilience benefits must be balanced with security, availability, compliance, and provider dependency', 'Only screen colour', 'Only social-media reach', 'Cloud removes all risk'], 0, 'Cloud use creates powerful benefits but also governance, security, and continuity considerations.'), ('An expert system gives a conclusion with no explanation. What control is most valuable?', ['Explainability, rule validation, change control, and expert review', 'Higher monitor resolution', 'More advertising', 'Disabling logs'], 0, 'Decision-support technologies need transparent, governed knowledge and validation.'), ('A dashboard shows total sales but managers need product, region, and month analysis. What capability is missing?', ['Multidimensional OLAP analysis', 'Encryption', 'Physical security', 'Source-code escrow'], 0, 'OLAP supports slicing and analysis by several dimensions.')]}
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
