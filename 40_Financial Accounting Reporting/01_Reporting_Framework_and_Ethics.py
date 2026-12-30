import streamlit as st
import random
st.set_page_config(page_title='Chapter 1 Quiz - Reporting Framework and Ethics',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 1: Reporting Framework and Ethics')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Conceptual Framework?', ['a framework supporting consistent financial reporting concepts', 'a tax return', 'an audit opinion', 'a company budget'], 0, 'Conceptual Framework means a framework supporting consistent financial reporting concepts.'), ('What best describes Relevance?', ["information capable of influencing users' decisions", 'information that is always historic', 'information that is secret', 'information that is lengthy'], 0, "Relevance means information capable of influencing users' decisions."), ('What best describes Faithful representation?', ['complete, neutral and free from error to the maximum extent possible', 'optimistic reporting', 'cash-only reporting', 'management preference'], 0, 'Faithful representation means complete, neutral and free from error to the maximum extent possible.'), ('What best describes Professional ethics?', ['integrity, objectivity and professional behaviour in reporting', 'profit maximisation only', 'avoiding judgement', 'management loyalty above all'], 0, 'Professional ethics means integrity, objectivity and professional behaviour in reporting.')], 'Medium': [('Which treatment correctly applies Conceptual Framework?', ['a framework supporting consistent financial reporting concepts', 'a tax return', 'an audit opinion', 'a company budget'], 0, 'The correct treatment is a framework supporting consistent financial reporting concepts.'), ('Which treatment correctly applies Relevance?', ["information capable of influencing users' decisions", 'information that is always historic', 'information that is secret', 'information that is lengthy'], 0, "The correct treatment is information capable of influencing users' decisions."), ('Which treatment correctly applies Faithful representation?', ['complete, neutral and free from error to the maximum extent possible', 'optimistic reporting', 'cash-only reporting', 'management preference'], 0, 'The correct treatment is complete, neutral and free from error to the maximum extent possible.'), ('Which treatment correctly applies Professional ethics?', ['integrity, objectivity and professional behaviour in reporting', 'profit maximisation only', 'avoiding judgement', 'management loyalty above all'], 0, 'The correct treatment is integrity, objectivity and professional behaviour in reporting.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Conceptual Framework?', ['a framework supporting consistent financial reporting concepts', 'a tax return', 'an audit opinion', 'a company budget'], 0, 'Apply Conceptual Framework as follows: a framework supporting consistent financial reporting concepts.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Relevance?', ["information capable of influencing users' decisions", 'information that is always historic', 'information that is secret', 'information that is lengthy'], 0, "Apply Relevance as follows: information capable of influencing users' decisions."), ('In an IFRS reporting scenario, which response shows the strongest understanding of Faithful representation?', ['complete, neutral and free from error to the maximum extent possible', 'optimistic reporting', 'cash-only reporting', 'management preference'], 0, 'Apply Faithful representation as follows: complete, neutral and free from error to the maximum extent possible.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Professional ethics?', ['integrity, objectivity and professional behaviour in reporting', 'profit maximisation only', 'avoiding judgement', 'management loyalty above all'], 0, 'Apply Professional ethics as follows: integrity, objectivity and professional behaviour in reporting.')]}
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
