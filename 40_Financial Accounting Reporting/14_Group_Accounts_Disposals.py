import streamlit as st
import random
st.set_page_config(page_title='Chapter 14 Quiz - Group Accounts Disposals',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 14: Group Accounts Disposals')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Loss of control?', ['derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss', 'continued full consolidation', 'inventory write-down only', 'no accounting entry'], 0, 'Loss of control means derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss.'), ('What best describes Partial disposal without loss of control?', ['an equity transaction between owners', 'gain in profit or loss in every case', 'discontinuation of consolidation', 'recognition as revenue'], 0, 'Partial disposal without loss of control means an equity transaction between owners.'), ('What best describes Retained investment after loss of control?', ['remeasurement at fair value on the date control is lost', 'retention at old carrying amount always', 'write-off automatically', 'classification as inventory'], 0, 'Retained investment after loss of control means remeasurement at fair value on the date control is lost.'), ('What best describes Discontinued operation?', ['a disposed or held-for-sale major component meeting IFRS 5 criteria', 'every asset sale', 'every subsidiary dividend', 'a minor routine disposal'], 0, 'Discontinued operation means a disposed or held-for-sale major component meeting IFRS 5 criteria.')], 'Medium': [('Which treatment correctly applies Loss of control?', ['derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss', 'continued full consolidation', 'inventory write-down only', 'no accounting entry'], 0, 'The correct treatment is derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss.'), ('Which treatment correctly applies Partial disposal without loss of control?', ['an equity transaction between owners', 'gain in profit or loss in every case', 'discontinuation of consolidation', 'recognition as revenue'], 0, 'The correct treatment is an equity transaction between owners.'), ('Which treatment correctly applies Retained investment after loss of control?', ['remeasurement at fair value on the date control is lost', 'retention at old carrying amount always', 'write-off automatically', 'classification as inventory'], 0, 'The correct treatment is remeasurement at fair value on the date control is lost.'), ('Which treatment correctly applies Discontinued operation?', ['a disposed or held-for-sale major component meeting IFRS 5 criteria', 'every asset sale', 'every subsidiary dividend', 'a minor routine disposal'], 0, 'The correct treatment is a disposed or held-for-sale major component meeting IFRS 5 criteria.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Loss of control?', ['derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss', 'continued full consolidation', 'inventory write-down only', 'no accounting entry'], 0, 'Apply Loss of control as follows: derecognition of subsidiary assets, liabilities and NCI with resulting gain or loss.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Partial disposal without loss of control?', ['an equity transaction between owners', 'gain in profit or loss in every case', 'discontinuation of consolidation', 'recognition as revenue'], 0, 'Apply Partial disposal without loss of control as follows: an equity transaction between owners.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Retained investment after loss of control?', ['remeasurement at fair value on the date control is lost', 'retention at old carrying amount always', 'write-off automatically', 'classification as inventory'], 0, 'Apply Retained investment after loss of control as follows: remeasurement at fair value on the date control is lost.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Discontinued operation?', ['a disposed or held-for-sale major component meeting IFRS 5 criteria', 'every asset sale', 'every subsidiary dividend', 'a minor routine disposal'], 0, 'Apply Discontinued operation as follows: a disposed or held-for-sale major component meeting IFRS 5 criteria.')]}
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
