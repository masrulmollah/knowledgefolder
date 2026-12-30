import streamlit as st
st.set_page_config(page_title='Chapter 13: Business Planning and Functional Strategies',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 13: Business Planning and Functional Strategies')
QUESTION_BANK={'Easy': [('What best describes Marketing strategy?', ['target markets and the marketing mix', 'payroll processing', 'audit fees', 'debt repayment only'], 0, 'Marketing strategy means target markets and the marketing mix.'), ('What best describes HR strategy?', ['workforce quantity, skills, development and reward', 'selling price only', 'IT hardware only', 'tax only'], 0, 'HR strategy means workforce quantity, skills, development and reward.'), ('What best describes Operations strategy?', ['choices supporting cost, quality, speed, dependability and flexibility', 'advertising only', 'governance only', 'financing only'], 0, 'Operations strategy means choices supporting cost, quality, speed, dependability and flexibility.'), ('What best describes R&D strategy?', ['balancing current product support with future innovation', 'immediate cost cutting only', 'basic research only', 'no market input'], 0, 'R&D strategy means balancing current product support with future innovation.')], 'Medium': [('A manager needs to apply Marketing strategy. Which interpretation is correct?', ['target markets and the marketing mix', 'payroll processing', 'audit fees', 'debt repayment only'], 0, 'Applied correctly, Marketing strategy means target markets and the marketing mix.'), ('A manager needs to apply HR strategy. Which interpretation is correct?', ['workforce quantity, skills, development and reward', 'selling price only', 'IT hardware only', 'tax only'], 0, 'Applied correctly, HR strategy means workforce quantity, skills, development and reward.'), ('A manager needs to apply Operations strategy. Which interpretation is correct?', ['choices supporting cost, quality, speed, dependability and flexibility', 'advertising only', 'governance only', 'financing only'], 0, 'Applied correctly, Operations strategy means choices supporting cost, quality, speed, dependability and flexibility.'), ('A manager needs to apply R&D strategy. Which interpretation is correct?', ['balancing current product support with future innovation', 'immediate cost cutting only', 'basic research only', 'no market input'], 0, 'Applied correctly, R&D strategy means balancing current product support with future innovation.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Marketing strategy?', ['target markets and the marketing mix', 'payroll processing', 'audit fees', 'debt repayment only'], 0, 'The scenario should apply Marketing strategy as target markets and the marketing mix.'), ('In a strategic scenario, which statement shows the strongest understanding of HR strategy?', ['workforce quantity, skills, development and reward', 'selling price only', 'IT hardware only', 'tax only'], 0, 'The scenario should apply HR strategy as workforce quantity, skills, development and reward.'), ('In a strategic scenario, which statement shows the strongest understanding of Operations strategy?', ['choices supporting cost, quality, speed, dependability and flexibility', 'advertising only', 'governance only', 'financing only'], 0, 'The scenario should apply Operations strategy as choices supporting cost, quality, speed, dependability and flexibility.'), ('In a strategic scenario, which statement shows the strongest understanding of R&D strategy?', ['balancing current product support with future innovation', 'immediate cost cutting only', 'basic research only', 'no market input'], 0, 'The scenario should apply R&D strategy as balancing current product support with future innovation.')]}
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
