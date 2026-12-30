import streamlit as st
st.set_page_config(page_title='Chapter 8: Products and Markets',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 8: Products and Markets')
QUESTION_BANK={'Easy': [('What best describes BCG Star?', ['high share in a high-growth market', 'low share in low growth', 'high share in low growth', 'low share in high growth'], 0, 'BCG Star means high share in a high-growth market.'), ('What best describes Cash Cow?', ['high share in a low-growth market', 'low share in low growth', 'high share in high growth', 'low share in high growth'], 0, 'Cash Cow means high share in a low-growth market.'), ('What best describes Cost leadership?', ['competing through a lower cost base', 'targeting a niche through uniqueness', 'avoiding scale', 'charging the highest cost'], 0, 'Cost leadership means competing through a lower cost base.'), ('What best describes Focused differentiation?', ['a distinctive offer to a narrow segment', 'lowest cost across the whole market', 'no target segment', 'identical offers to everyone'], 0, 'Focused differentiation means a distinctive offer to a narrow segment.')], 'Medium': [('A manager needs to apply BCG Star. Which interpretation is correct?', ['high share in a high-growth market', 'low share in low growth', 'high share in low growth', 'low share in high growth'], 0, 'Applied correctly, BCG Star means high share in a high-growth market.'), ('A manager needs to apply Cash Cow. Which interpretation is correct?', ['high share in a low-growth market', 'low share in low growth', 'high share in high growth', 'low share in high growth'], 0, 'Applied correctly, Cash Cow means high share in a low-growth market.'), ('A manager needs to apply Cost leadership. Which interpretation is correct?', ['competing through a lower cost base', 'targeting a niche through uniqueness', 'avoiding scale', 'charging the highest cost'], 0, 'Applied correctly, Cost leadership means competing through a lower cost base.'), ('A manager needs to apply Focused differentiation. Which interpretation is correct?', ['a distinctive offer to a narrow segment', 'lowest cost across the whole market', 'no target segment', 'identical offers to everyone'], 0, 'Applied correctly, Focused differentiation means a distinctive offer to a narrow segment.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of BCG Star?', ['high share in a high-growth market', 'low share in low growth', 'high share in low growth', 'low share in high growth'], 0, 'The scenario should apply BCG Star as high share in a high-growth market.'), ('In a strategic scenario, which statement shows the strongest understanding of Cash Cow?', ['high share in a low-growth market', 'low share in low growth', 'high share in high growth', 'low share in high growth'], 0, 'The scenario should apply Cash Cow as high share in a low-growth market.'), ('In a strategic scenario, which statement shows the strongest understanding of Cost leadership?', ['competing through a lower cost base', 'targeting a niche through uniqueness', 'avoiding scale', 'charging the highest cost'], 0, 'The scenario should apply Cost leadership as competing through a lower cost base.'), ('In a strategic scenario, which statement shows the strongest understanding of Focused differentiation?', ['a distinctive offer to a narrow segment', 'lowest cost across the whole market', 'no target segment', 'identical offers to everyone'], 0, 'The scenario should apply Focused differentiation as a distinctive offer to a narrow segment.')]}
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
