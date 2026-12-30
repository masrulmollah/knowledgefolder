import streamlit as st
st.set_page_config(page_title='Chapter 11: Methods of Development',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 11: Methods of Development')
QUESTION_BANK={'Easy': [('What best describes Organic growth?', ['development using internal resources', 'buying another company', 'licensing a franchise only', 'closing operations'], 0, 'Organic growth means development using internal resources.'), ('What best describes Acquisition?', ['obtaining control of another business', 'sharing advertising only', 'hiring one employee', 'selling one product'], 0, 'Acquisition means obtaining control of another business.'), ('What best describes Strategic alliance?', ['cooperation between independent organisations', 'a full merger in every case', 'internal restructuring only', 'a tax payment'], 0, 'Strategic alliance means cooperation between independent organisations.'), ('What best describes Franchising?', ['licensing a brand and business system to an operator', 'setting tax rates', 'transferring regulation', 'removing standards'], 0, 'Franchising means licensing a brand and business system to an operator.')], 'Medium': [('A manager needs to apply Organic growth. Which interpretation is correct?', ['development using internal resources', 'buying another company', 'licensing a franchise only', 'closing operations'], 0, 'Applied correctly, Organic growth means development using internal resources.'), ('A manager needs to apply Acquisition. Which interpretation is correct?', ['obtaining control of another business', 'sharing advertising only', 'hiring one employee', 'selling one product'], 0, 'Applied correctly, Acquisition means obtaining control of another business.'), ('A manager needs to apply Strategic alliance. Which interpretation is correct?', ['cooperation between independent organisations', 'a full merger in every case', 'internal restructuring only', 'a tax payment'], 0, 'Applied correctly, Strategic alliance means cooperation between independent organisations.'), ('A manager needs to apply Franchising. Which interpretation is correct?', ['licensing a brand and business system to an operator', 'setting tax rates', 'transferring regulation', 'removing standards'], 0, 'Applied correctly, Franchising means licensing a brand and business system to an operator.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Organic growth?', ['development using internal resources', 'buying another company', 'licensing a franchise only', 'closing operations'], 0, 'The scenario should apply Organic growth as development using internal resources.'), ('In a strategic scenario, which statement shows the strongest understanding of Acquisition?', ['obtaining control of another business', 'sharing advertising only', 'hiring one employee', 'selling one product'], 0, 'The scenario should apply Acquisition as obtaining control of another business.'), ('In a strategic scenario, which statement shows the strongest understanding of Strategic alliance?', ['cooperation between independent organisations', 'a full merger in every case', 'internal restructuring only', 'a tax payment'], 0, 'The scenario should apply Strategic alliance as cooperation between independent organisations.'), ('In a strategic scenario, which statement shows the strongest understanding of Franchising?', ['licensing a brand and business system to an operator', 'setting tax rates', 'transferring regulation', 'removing standards'], 0, 'The scenario should apply Franchising as licensing a brand and business system to an operator.')]}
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
