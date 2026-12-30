import streamlit as st
st.set_page_config(page_title='Chapter 3: Purpose of an Organisation',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 3: Purpose of an Organisation')
QUESTION_BANK={'Easy': [('What best describes Mission?', ["the organisation's fundamental purpose", 'a weekly cash balance', 'a competitor forecast', 'a tax rate'], 0, "Mission means the organisation's fundamental purpose."), ('What best describes Vision?', ['a desired future state', 'a past transaction', 'a daily procedure', 'a control account'], 0, 'Vision means a desired future state.'), ('What best describes Mendelow matrix?', ['mapping stakeholders by power and interest', 'mapping products by growth and share', 'mapping risks by transfer and acceptance', 'mapping activities by cost only'], 0, 'Mendelow matrix means mapping stakeholders by power and interest.'), ('What best describes Critical success factor?', ['an area where satisfactory performance is essential', 'any accounting entry', 'a legal entity', 'a historic cost'], 0, 'Critical success factor means an area where satisfactory performance is essential.')], 'Medium': [('A manager needs to apply Mission. Which interpretation is correct?', ["the organisation's fundamental purpose", 'a weekly cash balance', 'a competitor forecast', 'a tax rate'], 0, "Applied correctly, Mission means the organisation's fundamental purpose."), ('A manager needs to apply Vision. Which interpretation is correct?', ['a desired future state', 'a past transaction', 'a daily procedure', 'a control account'], 0, 'Applied correctly, Vision means a desired future state.'), ('A manager needs to apply Mendelow matrix. Which interpretation is correct?', ['mapping stakeholders by power and interest', 'mapping products by growth and share', 'mapping risks by transfer and acceptance', 'mapping activities by cost only'], 0, 'Applied correctly, Mendelow matrix means mapping stakeholders by power and interest.'), ('A manager needs to apply Critical success factor. Which interpretation is correct?', ['an area where satisfactory performance is essential', 'any accounting entry', 'a legal entity', 'a historic cost'], 0, 'Applied correctly, Critical success factor means an area where satisfactory performance is essential.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Mission?', ["the organisation's fundamental purpose", 'a weekly cash balance', 'a competitor forecast', 'a tax rate'], 0, "The scenario should apply Mission as the organisation's fundamental purpose."), ('In a strategic scenario, which statement shows the strongest understanding of Vision?', ['a desired future state', 'a past transaction', 'a daily procedure', 'a control account'], 0, 'The scenario should apply Vision as a desired future state.'), ('In a strategic scenario, which statement shows the strongest understanding of Mendelow matrix?', ['mapping stakeholders by power and interest', 'mapping products by growth and share', 'mapping risks by transfer and acceptance', 'mapping activities by cost only'], 0, 'The scenario should apply Mendelow matrix as mapping stakeholders by power and interest.'), ('In a strategic scenario, which statement shows the strongest understanding of Critical success factor?', ['an area where satisfactory performance is essential', 'any accounting entry', 'a legal entity', 'a historic cost'], 0, 'The scenario should apply Critical success factor as an area where satisfactory performance is essential.')]}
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
