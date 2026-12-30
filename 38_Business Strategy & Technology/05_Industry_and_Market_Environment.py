import streamlit as st
st.set_page_config(page_title='Chapter 5: Industry and Market Environment',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 5: Industry and Market Environment')
QUESTION_BANK={'Easy': [('What best describes Five Forces?', ['assessment of competitive pressures and industry attractiveness', 'employee appraisal', 'financial reporting', 'project scheduling'], 0, 'Five Forces means assessment of competitive pressures and industry attractiveness.'), ('What best describes Threat of substitutes?', ['pressure from alternative solutions to the same need', 'pressure from employees', 'a tax change', 'an internal control'], 0, 'Threat of substitutes means pressure from alternative solutions to the same need.'), ('What best describes Buyer power?', ['customer ability to demand favourable terms', 'supplier ownership', 'government authority', 'staff flexibility'], 0, 'Buyer power means customer ability to demand favourable terms.'), ('What best describes Entry barriers?', ['factors that make market entry difficult', 'factors that increase substitutes', 'customer segmentation', 'internal reporting lines'], 0, 'Entry barriers means factors that make market entry difficult.')], 'Medium': [('A manager needs to apply Five Forces. Which interpretation is correct?', ['assessment of competitive pressures and industry attractiveness', 'employee appraisal', 'financial reporting', 'project scheduling'], 0, 'Applied correctly, Five Forces means assessment of competitive pressures and industry attractiveness.'), ('A manager needs to apply Threat of substitutes. Which interpretation is correct?', ['pressure from alternative solutions to the same need', 'pressure from employees', 'a tax change', 'an internal control'], 0, 'Applied correctly, Threat of substitutes means pressure from alternative solutions to the same need.'), ('A manager needs to apply Buyer power. Which interpretation is correct?', ['customer ability to demand favourable terms', 'supplier ownership', 'government authority', 'staff flexibility'], 0, 'Applied correctly, Buyer power means customer ability to demand favourable terms.'), ('A manager needs to apply Entry barriers. Which interpretation is correct?', ['factors that make market entry difficult', 'factors that increase substitutes', 'customer segmentation', 'internal reporting lines'], 0, 'Applied correctly, Entry barriers means factors that make market entry difficult.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Five Forces?', ['assessment of competitive pressures and industry attractiveness', 'employee appraisal', 'financial reporting', 'project scheduling'], 0, 'The scenario should apply Five Forces as assessment of competitive pressures and industry attractiveness.'), ('In a strategic scenario, which statement shows the strongest understanding of Threat of substitutes?', ['pressure from alternative solutions to the same need', 'pressure from employees', 'a tax change', 'an internal control'], 0, 'The scenario should apply Threat of substitutes as pressure from alternative solutions to the same need.'), ('In a strategic scenario, which statement shows the strongest understanding of Buyer power?', ['customer ability to demand favourable terms', 'supplier ownership', 'government authority', 'staff flexibility'], 0, 'The scenario should apply Buyer power as customer ability to demand favourable terms.'), ('In a strategic scenario, which statement shows the strongest understanding of Entry barriers?', ['factors that make market entry difficult', 'factors that increase substitutes', 'customer segmentation', 'internal reporting lines'], 0, 'The scenario should apply Entry barriers as factors that make market entry difficult.')]}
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
