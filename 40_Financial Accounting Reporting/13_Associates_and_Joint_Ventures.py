import streamlit as st
import random
st.set_page_config(page_title='Chapter 13 Quiz - Associates and Joint Ventures',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 13: Associates and Joint Ventures')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Significant influence?', ['power to participate in financial and operating policy decisions without control', 'complete control', 'no involvement', 'contractual right to cash only'], 0, 'Significant influence means power to participate in financial and operating policy decisions without control.'), ('What best describes Associate?', ['an entity over which the investor has significant influence', 'every subsidiary', 'every customer', 'every joint operation'], 0, 'Associate means an entity over which the investor has significant influence.'), ('What best describes Equity method?', ["initial cost adjusted for the investor's share of post-acquisition results and other movements", 'line-by-line consolidation', 'cash accounting', 'measurement at inventory cost'], 0, "Equity method means initial cost adjusted for the investor's share of post-acquisition results and other movements."), ('What best describes Joint control?', ['contractually agreed sharing of control requiring unanimous consent for relevant decisions', 'majority vote by one party', 'significant influence only', 'management control without agreement'], 0, 'Joint control means contractually agreed sharing of control requiring unanimous consent for relevant decisions.')], 'Medium': [('Which treatment correctly applies Significant influence?', ['power to participate in financial and operating policy decisions without control', 'complete control', 'no involvement', 'contractual right to cash only'], 0, 'The correct treatment is power to participate in financial and operating policy decisions without control.'), ('Which treatment correctly applies Associate?', ['an entity over which the investor has significant influence', 'every subsidiary', 'every customer', 'every joint operation'], 0, 'The correct treatment is an entity over which the investor has significant influence.'), ('Which treatment correctly applies Equity method?', ["initial cost adjusted for the investor's share of post-acquisition results and other movements", 'line-by-line consolidation', 'cash accounting', 'measurement at inventory cost'], 0, "The correct treatment is initial cost adjusted for the investor's share of post-acquisition results and other movements."), ('Which treatment correctly applies Joint control?', ['contractually agreed sharing of control requiring unanimous consent for relevant decisions', 'majority vote by one party', 'significant influence only', 'management control without agreement'], 0, 'The correct treatment is contractually agreed sharing of control requiring unanimous consent for relevant decisions.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Significant influence?', ['power to participate in financial and operating policy decisions without control', 'complete control', 'no involvement', 'contractual right to cash only'], 0, 'Apply Significant influence as follows: power to participate in financial and operating policy decisions without control.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Associate?', ['an entity over which the investor has significant influence', 'every subsidiary', 'every customer', 'every joint operation'], 0, 'Apply Associate as follows: an entity over which the investor has significant influence.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Equity method?', ["initial cost adjusted for the investor's share of post-acquisition results and other movements", 'line-by-line consolidation', 'cash accounting', 'measurement at inventory cost'], 0, "Apply Equity method as follows: initial cost adjusted for the investor's share of post-acquisition results and other movements."), ('In an IFRS reporting scenario, which response shows the strongest understanding of Joint control?', ['contractually agreed sharing of control requiring unanimous consent for relevant decisions', 'majority vote by one party', 'significant influence only', 'management control without agreement'], 0, 'Apply Joint control as follows: contractually agreed sharing of control requiring unanimous consent for relevant decisions.')]}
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
