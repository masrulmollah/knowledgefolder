import streamlit as st
st.set_page_config(page_title='Chapter 17: Spreadsheet Functionality',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 17: Spreadsheet Functionality')
QUESTION_BANK={'Easy': [('What best describes SUMIF?', ['summing values that meet one criterion', 'measuring dispersion', 'ranking values', 'calculating correlation'], 0, 'SUMIF means summing values that meet one criterion.'), ('What best describes COUNTIFS?', ['counting records that meet multiple criteria', 'calculating an average', 'estimating a trend', 'adding all values'], 0, 'COUNTIFS means counting records that meet multiple criteria.'), ('What best describes CORREL?', ['measuring strength and direction of a linear relationship', 'summing criteria', 'ranking values', 'testing an IF condition'], 0, 'CORREL means measuring strength and direction of a linear relationship.'), ('What best describes Absolute reference?', ['a cell reference such as $A$1 that remains fixed when copied', 'a reference that always moves', 'a text label', 'a hidden formula'], 0, 'Absolute reference means a cell reference such as $A$1 that remains fixed when copied.')], 'Medium': [('A manager needs to apply SUMIF. Which interpretation is correct?', ['summing values that meet one criterion', 'measuring dispersion', 'ranking values', 'calculating correlation'], 0, 'Applied correctly, SUMIF means summing values that meet one criterion.'), ('A manager needs to apply COUNTIFS. Which interpretation is correct?', ['counting records that meet multiple criteria', 'calculating an average', 'estimating a trend', 'adding all values'], 0, 'Applied correctly, COUNTIFS means counting records that meet multiple criteria.'), ('A manager needs to apply CORREL. Which interpretation is correct?', ['measuring strength and direction of a linear relationship', 'summing criteria', 'ranking values', 'testing an IF condition'], 0, 'Applied correctly, CORREL means measuring strength and direction of a linear relationship.'), ('A manager needs to apply Absolute reference. Which interpretation is correct?', ['a cell reference such as $A$1 that remains fixed when copied', 'a reference that always moves', 'a text label', 'a hidden formula'], 0, 'Applied correctly, Absolute reference means a cell reference such as $A$1 that remains fixed when copied.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of SUMIF?', ['summing values that meet one criterion', 'measuring dispersion', 'ranking values', 'calculating correlation'], 0, 'The scenario should apply SUMIF as summing values that meet one criterion.'), ('In a strategic scenario, which statement shows the strongest understanding of COUNTIFS?', ['counting records that meet multiple criteria', 'calculating an average', 'estimating a trend', 'adding all values'], 0, 'The scenario should apply COUNTIFS as counting records that meet multiple criteria.'), ('In a strategic scenario, which statement shows the strongest understanding of CORREL?', ['measuring strength and direction of a linear relationship', 'summing criteria', 'ranking values', 'testing an IF condition'], 0, 'The scenario should apply CORREL as measuring strength and direction of a linear relationship.'), ('In a strategic scenario, which statement shows the strongest understanding of Absolute reference?', ['a cell reference such as $A$1 that remains fixed when copied', 'a reference that always moves', 'a text label', 'a hidden formula'], 0, 'The scenario should apply Absolute reference as a cell reference such as $A$1 that remains fixed when copied.')]}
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
