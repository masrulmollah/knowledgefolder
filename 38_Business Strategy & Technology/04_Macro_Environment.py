import streamlit as st
st.set_page_config(page_title='Chapter 4: Macro Environment',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 4: Macro Environment')
QUESTION_BANK={'Easy': [('What best describes PESTEL?', ['analysis of macro-environmental influences', 'analysis of internal resources only', 'an audit procedure', 'a product cost calculation'], 0, 'PESTEL means analysis of macro-environmental influences.'), ('What best describes Scenario planning?', ['development of plausible alternative futures', 'one guaranteed forecast', 'only a historic trend', 'only a monthly budget'], 0, 'Scenario planning means development of plausible alternative futures.'), ('What best describes Natural capital?', ['stocks of natural resources providing benefits', 'only cash', 'only machinery', 'only patents'], 0, 'Natural capital means stocks of natural resources providing benefits.'), ("What best describes Porter's Diamond?", ['determinants of national competitive advantage', 'stakeholder power and interest', 'product growth and share', 'risk responses'], 0, "Porter's Diamond means determinants of national competitive advantage.")], 'Medium': [('A manager needs to apply PESTEL. Which interpretation is correct?', ['analysis of macro-environmental influences', 'analysis of internal resources only', 'an audit procedure', 'a product cost calculation'], 0, 'Applied correctly, PESTEL means analysis of macro-environmental influences.'), ('A manager needs to apply Scenario planning. Which interpretation is correct?', ['development of plausible alternative futures', 'one guaranteed forecast', 'only a historic trend', 'only a monthly budget'], 0, 'Applied correctly, Scenario planning means development of plausible alternative futures.'), ('A manager needs to apply Natural capital. Which interpretation is correct?', ['stocks of natural resources providing benefits', 'only cash', 'only machinery', 'only patents'], 0, 'Applied correctly, Natural capital means stocks of natural resources providing benefits.'), ("A manager needs to apply Porter's Diamond. Which interpretation is correct?", ['determinants of national competitive advantage', 'stakeholder power and interest', 'product growth and share', 'risk responses'], 0, "Applied correctly, Porter's Diamond means determinants of national competitive advantage.")], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of PESTEL?', ['analysis of macro-environmental influences', 'analysis of internal resources only', 'an audit procedure', 'a product cost calculation'], 0, 'The scenario should apply PESTEL as analysis of macro-environmental influences.'), ('In a strategic scenario, which statement shows the strongest understanding of Scenario planning?', ['development of plausible alternative futures', 'one guaranteed forecast', 'only a historic trend', 'only a monthly budget'], 0, 'The scenario should apply Scenario planning as development of plausible alternative futures.'), ('In a strategic scenario, which statement shows the strongest understanding of Natural capital?', ['stocks of natural resources providing benefits', 'only cash', 'only machinery', 'only patents'], 0, 'The scenario should apply Natural capital as stocks of natural resources providing benefits.'), ("In a strategic scenario, which statement shows the strongest understanding of Porter's Diamond?", ['determinants of national competitive advantage', 'stakeholder power and interest', 'product growth and share', 'risk responses'], 0, "The scenario should apply Porter's Diamond as determinants of national competitive advantage.")]}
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
