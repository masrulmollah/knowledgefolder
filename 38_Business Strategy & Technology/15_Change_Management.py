import streamlit as st
st.set_page_config(page_title='Chapter 15: Change Management',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 15: Change Management')
QUESTION_BANK={'Easy': [('What best describes Unfreeze?', ['preparing the organisation to leave its current state', 'embedding the final state', 'measuring profit only', 'returning to old behaviour'], 0, 'Unfreeze means preparing the organisation to leave its current state.'), ('What best describes Force-field analysis?', ['comparison of driving and restraining forces', 'comparison of revenue and profit', 'comparison of buyers and suppliers', 'comparison of knowledge and skills marks'], 0, 'Force-field analysis means comparison of driving and restraining forces.'), ('What best describes Participation?', ['involving people to build ownership and insight', 'guaranteeing agreement', 'removing leadership', 'eliminating cost'], 0, 'Participation means involving people to build ownership and insight.'), ('What best describes Refreeze?', ['embedding new behaviours in systems, culture and rewards', 'returning to the old process', 'stopping learning permanently', 'avoiding measurement'], 0, 'Refreeze means embedding new behaviours in systems, culture and rewards.')], 'Medium': [('A manager needs to apply Unfreeze. Which interpretation is correct?', ['preparing the organisation to leave its current state', 'embedding the final state', 'measuring profit only', 'returning to old behaviour'], 0, 'Applied correctly, Unfreeze means preparing the organisation to leave its current state.'), ('A manager needs to apply Force-field analysis. Which interpretation is correct?', ['comparison of driving and restraining forces', 'comparison of revenue and profit', 'comparison of buyers and suppliers', 'comparison of knowledge and skills marks'], 0, 'Applied correctly, Force-field analysis means comparison of driving and restraining forces.'), ('A manager needs to apply Participation. Which interpretation is correct?', ['involving people to build ownership and insight', 'guaranteeing agreement', 'removing leadership', 'eliminating cost'], 0, 'Applied correctly, Participation means involving people to build ownership and insight.'), ('A manager needs to apply Refreeze. Which interpretation is correct?', ['embedding new behaviours in systems, culture and rewards', 'returning to the old process', 'stopping learning permanently', 'avoiding measurement'], 0, 'Applied correctly, Refreeze means embedding new behaviours in systems, culture and rewards.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Unfreeze?', ['preparing the organisation to leave its current state', 'embedding the final state', 'measuring profit only', 'returning to old behaviour'], 0, 'The scenario should apply Unfreeze as preparing the organisation to leave its current state.'), ('In a strategic scenario, which statement shows the strongest understanding of Force-field analysis?', ['comparison of driving and restraining forces', 'comparison of revenue and profit', 'comparison of buyers and suppliers', 'comparison of knowledge and skills marks'], 0, 'The scenario should apply Force-field analysis as comparison of driving and restraining forces.'), ('In a strategic scenario, which statement shows the strongest understanding of Participation?', ['involving people to build ownership and insight', 'guaranteeing agreement', 'removing leadership', 'eliminating cost'], 0, 'The scenario should apply Participation as involving people to build ownership and insight.'), ('In a strategic scenario, which statement shows the strongest understanding of Refreeze?', ['embedding new behaviours in systems, culture and rewards', 'returning to the old process', 'stopping learning permanently', 'avoiding measurement'], 0, 'The scenario should apply Refreeze as embedding new behaviours in systems, culture and rewards.')]}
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
