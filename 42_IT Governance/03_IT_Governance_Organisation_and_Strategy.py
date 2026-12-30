import streamlit as st
st.set_page_config(page_title='Chapter 3 Quiz - IT Governance, Organisation and Strategy',page_icon="🖥️",layout="wide")
st.title("🖥️ IT Governance Quiz")
st.subheader('Chapter 3: IT Governance, Organisation and Strategy')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What is the primary objective of IT governance?', ['To use IT effectively and align it with business strategies and objectives', 'To increase IT budget regardless of value', 'To supervise every help-desk ticket', 'To design all software'], 0, "The handbook's sample material identifies alignment and effective use as the primary objective."), ('Which framework is commonly used for IT governance?', ['COBIT', 'GAAP', 'Six Sigma only', 'IAS 1'], 0, 'COBIT is explicitly identified as a common IT governance framework.'), ('What is a primary role of an IT steering committee?', ['To set direction and help align IT and business objectives', 'To perform daily IT operations', 'To write every program', 'To conduct external audits'], 0, 'The committee provides strategic direction rather than day-to-day operations.'), ('Which is an appropriate IT governance performance metric?', ['IT projects completed on time and budget', 'Marketing followers', 'Number of office chairs', 'Sales staff birthdays'], 0, 'The handbook uses projects delivered on time and budget as a relevant governance metric.')], 'Medium': [('COBIT and ITIL are used mainly to help organisations:', ['Align IT with business, manage risk, support compliance, and improve services', 'Prepare tax returns only', 'Replace management', 'Eliminate all technology costs'], 0, 'LO3 explicitly links governance frameworks with alignment, risk, and compliance.'), ('Technology architecture matters to strategy because it:', ['Shapes long-term capability, integration, scalability, and technology direction', 'Only changes screen colours', 'Is unrelated to investment', 'Applies only to auditors'], 0, 'LO3 requires explaining technology direction and architecture implications for long-term strategy.'), ('What should an IT strategy process include?', ['Development, approval, implementation, maintenance, and alignment review', 'Purchase only', 'Budget approval only', 'Outsourcing only'], 0, 'These stages are explicitly listed in LO3.'), ('Effective resource governance covers:', ['People, technology, and infrastructure', 'Hardware only', 'External audit only', 'Marketing only'], 0, 'LO3 includes efficient use of human resources, technology, and infrastructure.')], 'Hard': [('IT projects meet technical specifications but do not support business priorities. What is the main governance failure?', ['Weak strategic alignment and benefits governance', 'Weak antivirus only', 'Too much audit evidence', 'Excessive encryption'], 0, 'Technical completion is not enough if IT decisions do not support organisational objectives.'), ('A steering committee reviews cost but not benefits, risk, or strategic outcomes. What should be added?', ['Balanced KPIs, benefits realisation, risk reporting, and continuous monitoring', 'Only headcount data', 'Only vendor invoices', 'Only project names'], 0, 'LO3 requires performance evaluation through metrics, KPIs, and continuous monitoring.'), ('Business units buy incompatible systems independently. Which response is strongest?', ['Enterprise architecture, decision rights, standards, and portfolio governance', 'More local purchasing freedom without controls', 'A larger marketing budget', 'Removal of all policies'], 0, 'Architecture and governance help manage integration, duplication, and strategic consistency.'), ('A risk committee identifies major IT risks but assigns no owners or controls. What is missing?', ['Accountability and control design to mitigate identified risks', 'Another risk list only', 'A new logo', 'More social events'], 0, 'LO3 links risk assessment methodologies with establishment of controls.')]}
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
