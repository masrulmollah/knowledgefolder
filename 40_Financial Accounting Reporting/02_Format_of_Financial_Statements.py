import streamlit as st
import random
st.set_page_config(page_title='Chapter 2 Quiz - Format of Financial Statements',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 2: Format of Financial Statements')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Complete set of financial statements?', ['primary statements, notes and comparative information required by IAS 1', 'statement of profit only', 'tax return only', 'management accounts only'], 0, 'Complete set of financial statements means primary statements, notes and comparative information required by IAS 1.'), ('What best describes Current asset?', ['an asset expected to be realised in the normal operating cycle or within twelve months', 'every tangible asset', 'an asset held for more than five years', 'all goodwill'], 0, 'Current asset means an asset expected to be realised in the normal operating cycle or within twelve months.'), ('What best describes Materiality?', ["information whose omission or misstatement could influence users' decisions", 'every amount regardless of size or nature', 'only cash balances', 'only audited adjustments'], 0, "Materiality means information whose omission or misstatement could influence users' decisions."), ('What best describes Statement of changes in equity?', ['a statement reconciling movements in each component of equity', 'a cash budget', 'a tax computation', 'an inventory list'], 0, 'Statement of changes in equity means a statement reconciling movements in each component of equity.')], 'Medium': [('Which treatment correctly applies Complete set of financial statements?', ['primary statements, notes and comparative information required by IAS 1', 'statement of profit only', 'tax return only', 'management accounts only'], 0, 'The correct treatment is primary statements, notes and comparative information required by IAS 1.'), ('Which treatment correctly applies Current asset?', ['an asset expected to be realised in the normal operating cycle or within twelve months', 'every tangible asset', 'an asset held for more than five years', 'all goodwill'], 0, 'The correct treatment is an asset expected to be realised in the normal operating cycle or within twelve months.'), ('Which treatment correctly applies Materiality?', ["information whose omission or misstatement could influence users' decisions", 'every amount regardless of size or nature', 'only cash balances', 'only audited adjustments'], 0, "The correct treatment is information whose omission or misstatement could influence users' decisions."), ('Which treatment correctly applies Statement of changes in equity?', ['a statement reconciling movements in each component of equity', 'a cash budget', 'a tax computation', 'an inventory list'], 0, 'The correct treatment is a statement reconciling movements in each component of equity.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Complete set of financial statements?', ['primary statements, notes and comparative information required by IAS 1', 'statement of profit only', 'tax return only', 'management accounts only'], 0, 'Apply Complete set of financial statements as follows: primary statements, notes and comparative information required by IAS 1.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Current asset?', ['an asset expected to be realised in the normal operating cycle or within twelve months', 'every tangible asset', 'an asset held for more than five years', 'all goodwill'], 0, 'Apply Current asset as follows: an asset expected to be realised in the normal operating cycle or within twelve months.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Materiality?', ["information whose omission or misstatement could influence users' decisions", 'every amount regardless of size or nature', 'only cash balances', 'only audited adjustments'], 0, "Apply Materiality as follows: information whose omission or misstatement could influence users' decisions."), ('In an IFRS reporting scenario, which response shows the strongest understanding of Statement of changes in equity?', ['a statement reconciling movements in each component of equity', 'a cash budget', 'a tax computation', 'an inventory list'], 0, 'Apply Statement of changes in equity as follows: a statement reconciling movements in each component of equity.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="level")
questions=QUESTION_BANK[level]
if "quiz_level" not in st.session_state or st.session_state.quiz_level!=level:
    st.session_state.quiz_level=level
    st.session_state.answers={}
    st.session_state.submitted=False
c1,c2,c3=st.columns(3)
c1.metric("Questions",len(questions));c2.metric("Level",level);c3.metric("Pass mark","70%")
st.progress({"Easy":0.33,"Medium":0.66,"Hard":1.0}[level])
with st.form("quiz_form"):
    for i,q in enumerate(questions,start=1):
        prompt,options,correct,explanation=q
        st.markdown(f"### {i}. {prompt}")
        current=st.session_state.answers.get(i)
        selected_index=options.index(current) if current in options else None
        choice=st.radio("Select one answer",options,index=selected_index,key=f"q_{level}_{i}")
        st.session_state.answers[i]=choice
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted: st.session_state.submitted=True
if st.session_state.submitted:
    score=sum(1 for i,q in enumerate(questions,start=1) if st.session_state.answers.get(i)==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.divider();st.markdown("## Results")
    r1,r2,r3=st.columns(3)
    r1.metric("Score",f"{score} / {len(questions)}");r2.metric("Percentage",f"{pct}%");r3.metric("Status","Pass" if pct>=70 else "Review & retry")
    if pct>=70: st.success("Well done. You reached the pass mark.")
    else: st.warning("Review the explanations below and try again.")
    for i,q in enumerate(questions,start=1):
        answer=st.session_state.answers.get(i);right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if answer==right else 'Review'}",expanded=answer!=right):
            st.write(f"**Your answer:** {answer or 'Not answered'}");st.write(f"**Correct answer:** {right}");st.info(q[3])
if st.button("Reset this level",use_container_width=True):
    for i in range(1,len(questions)+1): st.session_state.pop(f"q_{level}_{i}",None)
    st.session_state.answers={};st.session_state.submitted=False;st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Financial Accounting and Reporting study material. Refer to current IFRS Standards for professional work.")
