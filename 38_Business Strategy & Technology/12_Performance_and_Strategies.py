import streamlit as st
st.set_page_config(page_title='Chapter 12: Performance and Strategies',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 12: Performance and Strategies')
QUESTION_BANK={'Easy': [('What best describes KPI?', ['a measure linked to an important performance objective', 'any transaction', 'a legal document', 'a job title'], 0, 'KPI means a measure linked to an important performance objective.'), ('What best describes Gross profit margin?', ['gross profit divided by revenue', 'revenue divided by assets', 'cash divided by debt', 'profit divided by employees'], 0, 'Gross profit margin means gross profit divided by revenue.'), ('What best describes Balanced Scorecard?', ['financial and non-financial performance perspectives', 'profit only', 'customer complaints only', 'budgets only'], 0, 'Balanced Scorecard means financial and non-financial performance perspectives.'), ('What best describes Variance analysis?', ['comparison of actual performance with a benchmark', 'comparison of mission statements', 'only competitor review', 'only cash forecasting'], 0, 'Variance analysis means comparison of actual performance with a benchmark.')], 'Medium': [('A manager needs to apply KPI. Which interpretation is correct?', ['a measure linked to an important performance objective', 'any transaction', 'a legal document', 'a job title'], 0, 'Applied correctly, KPI means a measure linked to an important performance objective.'), ('A manager needs to apply Gross profit margin. Which interpretation is correct?', ['gross profit divided by revenue', 'revenue divided by assets', 'cash divided by debt', 'profit divided by employees'], 0, 'Applied correctly, Gross profit margin means gross profit divided by revenue.'), ('A manager needs to apply Balanced Scorecard. Which interpretation is correct?', ['financial and non-financial performance perspectives', 'profit only', 'customer complaints only', 'budgets only'], 0, 'Applied correctly, Balanced Scorecard means financial and non-financial performance perspectives.'), ('A manager needs to apply Variance analysis. Which interpretation is correct?', ['comparison of actual performance with a benchmark', 'comparison of mission statements', 'only competitor review', 'only cash forecasting'], 0, 'Applied correctly, Variance analysis means comparison of actual performance with a benchmark.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of KPI?', ['a measure linked to an important performance objective', 'any transaction', 'a legal document', 'a job title'], 0, 'The scenario should apply KPI as a measure linked to an important performance objective.'), ('In a strategic scenario, which statement shows the strongest understanding of Gross profit margin?', ['gross profit divided by revenue', 'revenue divided by assets', 'cash divided by debt', 'profit divided by employees'], 0, 'The scenario should apply Gross profit margin as gross profit divided by revenue.'), ('In a strategic scenario, which statement shows the strongest understanding of Balanced Scorecard?', ['financial and non-financial performance perspectives', 'profit only', 'customer complaints only', 'budgets only'], 0, 'The scenario should apply Balanced Scorecard as financial and non-financial performance perspectives.'), ('In a strategic scenario, which statement shows the strongest understanding of Variance analysis?', ['comparison of actual performance with a benchmark', 'comparison of mission statements', 'only competitor review', 'only cash forecasting'], 0, 'The scenario should apply Variance analysis as comparison of actual performance with a benchmark.')]}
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
