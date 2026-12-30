import streamlit as st
st.set_page_config(page_title='Chapter 7: Strategic Options',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 7: Strategic Options')
QUESTION_BANK={'Easy': [('What best describes Market penetration?', ['existing products in existing markets', 'new products in new markets', 'existing products in new markets', 'new products in existing markets'], 0, 'Market penetration means existing products in existing markets.'), ('What best describes Market development?', ['existing products in new markets', 'new products in new markets', 'existing products in existing markets', 'new products in existing markets'], 0, 'Market development means existing products in new markets.'), ('What best describes Feasibility?', ['whether resources and capabilities can deliver an option', 'whether the option fits the environment only', 'whether every stakeholder agrees', 'whether it is already complete'], 0, 'Feasibility means whether resources and capabilities can deliver an option.'), ('What best describes Acceptability?', ['assessment of return, risk and stakeholder reaction', 'only resource availability', 'only market size', 'only legal form'], 0, 'Acceptability means assessment of return, risk and stakeholder reaction.')], 'Medium': [('A manager needs to apply Market penetration. Which interpretation is correct?', ['existing products in existing markets', 'new products in new markets', 'existing products in new markets', 'new products in existing markets'], 0, 'Applied correctly, Market penetration means existing products in existing markets.'), ('A manager needs to apply Market development. Which interpretation is correct?', ['existing products in new markets', 'new products in new markets', 'existing products in existing markets', 'new products in existing markets'], 0, 'Applied correctly, Market development means existing products in new markets.'), ('A manager needs to apply Feasibility. Which interpretation is correct?', ['whether resources and capabilities can deliver an option', 'whether the option fits the environment only', 'whether every stakeholder agrees', 'whether it is already complete'], 0, 'Applied correctly, Feasibility means whether resources and capabilities can deliver an option.'), ('A manager needs to apply Acceptability. Which interpretation is correct?', ['assessment of return, risk and stakeholder reaction', 'only resource availability', 'only market size', 'only legal form'], 0, 'Applied correctly, Acceptability means assessment of return, risk and stakeholder reaction.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Market penetration?', ['existing products in existing markets', 'new products in new markets', 'existing products in new markets', 'new products in existing markets'], 0, 'The scenario should apply Market penetration as existing products in existing markets.'), ('In a strategic scenario, which statement shows the strongest understanding of Market development?', ['existing products in new markets', 'new products in new markets', 'existing products in existing markets', 'new products in existing markets'], 0, 'The scenario should apply Market development as existing products in new markets.'), ('In a strategic scenario, which statement shows the strongest understanding of Feasibility?', ['whether resources and capabilities can deliver an option', 'whether the option fits the environment only', 'whether every stakeholder agrees', 'whether it is already complete'], 0, 'The scenario should apply Feasibility as whether resources and capabilities can deliver an option.'), ('In a strategic scenario, which statement shows the strongest understanding of Acceptability?', ['assessment of return, risk and stakeholder reaction', 'only resource availability', 'only market size', 'only legal form'], 0, 'The scenario should apply Acceptability as assessment of return, risk and stakeholder reaction.')]}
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
