import streamlit as st
import random
st.set_page_config(page_title='Chapter 9 Quiz - Other Standards',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 9: Other Standards')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Adjusting subsequent event?', ['an event providing evidence of conditions existing at the reporting date', 'every event after reporting date', 'a future budget', 'a new condition arising later only'], 0, 'Adjusting subsequent event means an event providing evidence of conditions existing at the reporting date.'), ('What best describes Provision?', ['a present obligation of uncertain timing or amount recognised when criteria are met', 'a possible asset', 'a reserve of cash', 'every future loss'], 0, 'Provision means a present obligation of uncertain timing or amount recognised when criteria are met.'), ('What best describes Deferred tax?', ['tax consequences of temporary differences and specified carry-forwards', 'current tax payable only', 'VAT collected', 'customs duty only'], 0, 'Deferred tax means tax consequences of temporary differences and specified carry-forwards.'), ('What best describes Impairment loss?', ['excess of carrying amount over recoverable amount', 'fair value over cost', 'cash inflow over outflow', 'revenue over expense'], 0, 'Impairment loss means excess of carrying amount over recoverable amount.')], 'Medium': [('Which treatment correctly applies Adjusting subsequent event?', ['an event providing evidence of conditions existing at the reporting date', 'every event after reporting date', 'a future budget', 'a new condition arising later only'], 0, 'The correct treatment is an event providing evidence of conditions existing at the reporting date.'), ('Which treatment correctly applies Provision?', ['a present obligation of uncertain timing or amount recognised when criteria are met', 'a possible asset', 'a reserve of cash', 'every future loss'], 0, 'The correct treatment is a present obligation of uncertain timing or amount recognised when criteria are met.'), ('Which treatment correctly applies Deferred tax?', ['tax consequences of temporary differences and specified carry-forwards', 'current tax payable only', 'VAT collected', 'customs duty only'], 0, 'The correct treatment is tax consequences of temporary differences and specified carry-forwards.'), ('Which treatment correctly applies Impairment loss?', ['excess of carrying amount over recoverable amount', 'fair value over cost', 'cash inflow over outflow', 'revenue over expense'], 0, 'The correct treatment is excess of carrying amount over recoverable amount.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Adjusting subsequent event?', ['an event providing evidence of conditions existing at the reporting date', 'every event after reporting date', 'a future budget', 'a new condition arising later only'], 0, 'Apply Adjusting subsequent event as follows: an event providing evidence of conditions existing at the reporting date.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Provision?', ['a present obligation of uncertain timing or amount recognised when criteria are met', 'a possible asset', 'a reserve of cash', 'every future loss'], 0, 'Apply Provision as follows: a present obligation of uncertain timing or amount recognised when criteria are met.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Deferred tax?', ['tax consequences of temporary differences and specified carry-forwards', 'current tax payable only', 'VAT collected', 'customs duty only'], 0, 'Apply Deferred tax as follows: tax consequences of temporary differences and specified carry-forwards.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Impairment loss?', ['excess of carrying amount over recoverable amount', 'fair value over cost', 'cash inflow over outflow', 'revenue over expense'], 0, 'Apply Impairment loss as follows: excess of carrying amount over recoverable amount.')]}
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
