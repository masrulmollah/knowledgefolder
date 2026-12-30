import streamlit as st
st.set_page_config(page_title='Chapter 2: Strategy and Organisations',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 2: Strategy and Organisations')
QUESTION_BANK={'Easy': [('What best describes Corporate strategy?', ['overall organisational direction and scope', 'daily scheduling', 'invoice processing', 'individual targets'], 0, 'Corporate strategy means overall organisational direction and scope.'), ('What best describes Emergent strategy?', ['strategy that develops through learning and action', 'a fixed annual budget', 'an audit plan', 'a tax policy'], 0, 'Emergent strategy means strategy that develops through learning and action.'), ('What best describes Rational planning model?', ['strategic analysis, choice and implementation', 'recruitment, training and reward', 'price, place and promotion', 'transfer, avoid and accept'], 0, 'Rational planning model means strategic analysis, choice and implementation.'), ('What best describes Resource-based view?', ['an inside-out focus on resources and competences', 'an outside-in industry-only view', 'a legal-only view', 'a budgeting technique'], 0, 'Resource-based view means an inside-out focus on resources and competences.')], 'Medium': [('A manager needs to apply Corporate strategy. Which interpretation is correct?', ['overall organisational direction and scope', 'daily scheduling', 'invoice processing', 'individual targets'], 0, 'Applied correctly, Corporate strategy means overall organisational direction and scope.'), ('A manager needs to apply Emergent strategy. Which interpretation is correct?', ['strategy that develops through learning and action', 'a fixed annual budget', 'an audit plan', 'a tax policy'], 0, 'Applied correctly, Emergent strategy means strategy that develops through learning and action.'), ('A manager needs to apply Rational planning model. Which interpretation is correct?', ['strategic analysis, choice and implementation', 'recruitment, training and reward', 'price, place and promotion', 'transfer, avoid and accept'], 0, 'Applied correctly, Rational planning model means strategic analysis, choice and implementation.'), ('A manager needs to apply Resource-based view. Which interpretation is correct?', ['an inside-out focus on resources and competences', 'an outside-in industry-only view', 'a legal-only view', 'a budgeting technique'], 0, 'Applied correctly, Resource-based view means an inside-out focus on resources and competences.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Corporate strategy?', ['overall organisational direction and scope', 'daily scheduling', 'invoice processing', 'individual targets'], 0, 'The scenario should apply Corporate strategy as overall organisational direction and scope.'), ('In a strategic scenario, which statement shows the strongest understanding of Emergent strategy?', ['strategy that develops through learning and action', 'a fixed annual budget', 'an audit plan', 'a tax policy'], 0, 'The scenario should apply Emergent strategy as strategy that develops through learning and action.'), ('In a strategic scenario, which statement shows the strongest understanding of Rational planning model?', ['strategic analysis, choice and implementation', 'recruitment, training and reward', 'price, place and promotion', 'transfer, avoid and accept'], 0, 'The scenario should apply Rational planning model as strategic analysis, choice and implementation.'), ('In a strategic scenario, which statement shows the strongest understanding of Resource-based view?', ['an inside-out focus on resources and competences', 'an outside-in industry-only view', 'a legal-only view', 'a budgeting technique'], 0, 'The scenario should apply Resource-based view as an inside-out focus on resources and competences.')]}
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
