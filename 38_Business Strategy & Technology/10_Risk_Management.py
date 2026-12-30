import streamlit as st
st.set_page_config(page_title='Chapter 10: Risk Management',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 10: Risk Management')
QUESTION_BANK={'Easy': [('What best describes TARA?', ['transfer, avoid, reduce and accept', 'test, analyse, report and approve', 'track, audit, review and apply', 'treat, allocate, rank and assess'], 0, 'TARA means transfer, avoid, reduce and accept.'), ('What best describes Risk appetite?', ['amount and type of risk an organisation is willing to pursue or retain', 'maximum possible profit', 'a list of controls', 'an insurance premium'], 0, 'Risk appetite means amount and type of risk an organisation is willing to pursue or retain.'), ('What best describes Standard deviation?', ['measure of dispersion around the mean', 'measure of average only', 'measure of market share', 'measure of ranking'], 0, 'Standard deviation means measure of dispersion around the mean.'), ('What best describes Business continuity?', ['preparation to maintain or restore critical operations', 'sales promotion', 'only insurance pricing', 'only recruitment'], 0, 'Business continuity means preparation to maintain or restore critical operations.')], 'Medium': [('A manager needs to apply TARA. Which interpretation is correct?', ['transfer, avoid, reduce and accept', 'test, analyse, report and approve', 'track, audit, review and apply', 'treat, allocate, rank and assess'], 0, 'Applied correctly, TARA means transfer, avoid, reduce and accept.'), ('A manager needs to apply Risk appetite. Which interpretation is correct?', ['amount and type of risk an organisation is willing to pursue or retain', 'maximum possible profit', 'a list of controls', 'an insurance premium'], 0, 'Applied correctly, Risk appetite means amount and type of risk an organisation is willing to pursue or retain.'), ('A manager needs to apply Standard deviation. Which interpretation is correct?', ['measure of dispersion around the mean', 'measure of average only', 'measure of market share', 'measure of ranking'], 0, 'Applied correctly, Standard deviation means measure of dispersion around the mean.'), ('A manager needs to apply Business continuity. Which interpretation is correct?', ['preparation to maintain or restore critical operations', 'sales promotion', 'only insurance pricing', 'only recruitment'], 0, 'Applied correctly, Business continuity means preparation to maintain or restore critical operations.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of TARA?', ['transfer, avoid, reduce and accept', 'test, analyse, report and approve', 'track, audit, review and apply', 'treat, allocate, rank and assess'], 0, 'The scenario should apply TARA as transfer, avoid, reduce and accept.'), ('In a strategic scenario, which statement shows the strongest understanding of Risk appetite?', ['amount and type of risk an organisation is willing to pursue or retain', 'maximum possible profit', 'a list of controls', 'an insurance premium'], 0, 'The scenario should apply Risk appetite as amount and type of risk an organisation is willing to pursue or retain.'), ('In a strategic scenario, which statement shows the strongest understanding of Standard deviation?', ['measure of dispersion around the mean', 'measure of average only', 'measure of market share', 'measure of ranking'], 0, 'The scenario should apply Standard deviation as measure of dispersion around the mean.'), ('In a strategic scenario, which statement shows the strongest understanding of Business continuity?', ['preparation to maintain or restore critical operations', 'sales promotion', 'only insurance pricing', 'only recruitment'], 0, 'The scenario should apply Business continuity as preparation to maintain or restore critical operations.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="difficulty")
questions=QUESTION_BANK[level]
if st.session_state.get("active_level")!=level:
    st.session_state.active_level=level
    st.session_state.submitted=False
    st.session_state.pop("saved_answers",None)
st.caption("A separate question set is loaded for each difficulty level.")
a,b,c=st.columns(3)
a.metric("Questions",len(questions)); b.metric("Level",level); c.metric("Pass mark","70%")
with st.form("quiz_"+level):
    answers=[]
    for i,q in enumerate(questions,1):
        st.markdown(f"### {i}. {q[0]}")
        answers.append(st.radio("Select one",q[1],index=None,key=f"{level}_q{i}"))
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted:
    st.session_state.submitted=True; st.session_state.saved_level=level; st.session_state.saved_answers=answers
if st.session_state.get("submitted") and st.session_state.get("saved_level")==level:
    saved=st.session_state.saved_answers
    score=sum(1 for x,q in zip(saved,questions) if x==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.subheader("Results")
    x,y,z=st.columns(3)
    x.metric("Score",f"{score}/{len(questions)}"); y.metric("Percentage",f"{pct}%"); z.metric("Status","Pass" if pct>=70 else "Review & retry")
    for i,(ans,q) in enumerate(zip(saved,questions),1):
        right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if ans==right else 'Review'}"):
            st.write("Your answer:",ans or "Not answered"); st.write("Correct answer:",right); st.info(q[3])
if st.button("Reset current level",use_container_width=True):
    for i in range(1,len(questions)+1): st.session_state.pop(f"{level}_q{i}",None)
    st.session_state.submitted=False; st.rerun()
