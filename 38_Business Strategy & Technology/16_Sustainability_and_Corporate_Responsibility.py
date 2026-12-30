import streamlit as st
st.set_page_config(page_title='Chapter 16: Ethics Sustainability and Corporate Responsibility',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 16: Ethics Sustainability and Corporate Responsibility')
QUESTION_BANK={'Easy': [('What best describes Integrity?', ['honesty and straightforwardness', 'profit at any cost', 'secrecy', 'avoidance of judgement'], 0, 'Integrity means honesty and straightforwardness.'), ('What best describes ESG?', ['environmental, social and governance considerations', 'economic, sales and growth', 'ethical, strategic and global', 'energy, systems and goals'], 0, 'ESG means environmental, social and governance considerations.'), ('What best describes Greenwashing?', ['misleading claims that overstate environmental performance', 'cleaning equipment', 'verified renewable investment', 'audited emissions reporting'], 0, 'Greenwashing means misleading claims that overstate environmental performance.'), ('What best describes Corporate responsibility?', ['consideration of wider impacts on stakeholders and society', 'legal ownership only', 'market share only', 'dividends only'], 0, 'Corporate responsibility means consideration of wider impacts on stakeholders and society.')], 'Medium': [('A manager needs to apply Integrity. Which interpretation is correct?', ['honesty and straightforwardness', 'profit at any cost', 'secrecy', 'avoidance of judgement'], 0, 'Applied correctly, Integrity means honesty and straightforwardness.'), ('A manager needs to apply ESG. Which interpretation is correct?', ['environmental, social and governance considerations', 'economic, sales and growth', 'ethical, strategic and global', 'energy, systems and goals'], 0, 'Applied correctly, ESG means environmental, social and governance considerations.'), ('A manager needs to apply Greenwashing. Which interpretation is correct?', ['misleading claims that overstate environmental performance', 'cleaning equipment', 'verified renewable investment', 'audited emissions reporting'], 0, 'Applied correctly, Greenwashing means misleading claims that overstate environmental performance.'), ('A manager needs to apply Corporate responsibility. Which interpretation is correct?', ['consideration of wider impacts on stakeholders and society', 'legal ownership only', 'market share only', 'dividends only'], 0, 'Applied correctly, Corporate responsibility means consideration of wider impacts on stakeholders and society.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Integrity?', ['honesty and straightforwardness', 'profit at any cost', 'secrecy', 'avoidance of judgement'], 0, 'The scenario should apply Integrity as honesty and straightforwardness.'), ('In a strategic scenario, which statement shows the strongest understanding of ESG?', ['environmental, social and governance considerations', 'economic, sales and growth', 'ethical, strategic and global', 'energy, systems and goals'], 0, 'The scenario should apply ESG as environmental, social and governance considerations.'), ('In a strategic scenario, which statement shows the strongest understanding of Greenwashing?', ['misleading claims that overstate environmental performance', 'cleaning equipment', 'verified renewable investment', 'audited emissions reporting'], 0, 'The scenario should apply Greenwashing as misleading claims that overstate environmental performance.'), ('In a strategic scenario, which statement shows the strongest understanding of Corporate responsibility?', ['consideration of wider impacts on stakeholders and society', 'legal ownership only', 'market share only', 'dividends only'], 0, 'The scenario should apply Corporate responsibility as consideration of wider impacts on stakeholders and society.')]}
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
