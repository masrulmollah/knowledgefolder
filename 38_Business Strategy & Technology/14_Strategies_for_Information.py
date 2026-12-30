import streamlit as st
st.set_page_config(page_title='Chapter 14: Strategies for Information',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 14: Strategies for Information')
QUESTION_BANK={'Easy': [('What best describes Knowledge management?', ['capture, sharing and application of organisational knowledge', 'deletion of experience', 'restriction of every document', 'replacement of people'], 0, 'Knowledge management means capture, sharing and application of organisational knowledge.'), ('What best describes Tacit knowledge?', ['personal know-how difficult to codify', 'a published procedure', 'a database table', 'a legal filing'], 0, 'Tacit knowledge means personal know-how difficult to codify.'), ('What best describes ERP?', ['integration of core processes and data across functions', 'creation of data silos', 'removal of controls', 'website hosting only'], 0, 'ERP means integration of core processes and data across functions.'), ('What best describes Data governance?', ['ownership, quality, access, security and retention rules', 'font standards only', 'server price only', 'marketing use only'], 0, 'Data governance means ownership, quality, access, security and retention rules.')], 'Medium': [('A manager needs to apply Knowledge management. Which interpretation is correct?', ['capture, sharing and application of organisational knowledge', 'deletion of experience', 'restriction of every document', 'replacement of people'], 0, 'Applied correctly, Knowledge management means capture, sharing and application of organisational knowledge.'), ('A manager needs to apply Tacit knowledge. Which interpretation is correct?', ['personal know-how difficult to codify', 'a published procedure', 'a database table', 'a legal filing'], 0, 'Applied correctly, Tacit knowledge means personal know-how difficult to codify.'), ('A manager needs to apply ERP. Which interpretation is correct?', ['integration of core processes and data across functions', 'creation of data silos', 'removal of controls', 'website hosting only'], 0, 'Applied correctly, ERP means integration of core processes and data across functions.'), ('A manager needs to apply Data governance. Which interpretation is correct?', ['ownership, quality, access, security and retention rules', 'font standards only', 'server price only', 'marketing use only'], 0, 'Applied correctly, Data governance means ownership, quality, access, security and retention rules.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Knowledge management?', ['capture, sharing and application of organisational knowledge', 'deletion of experience', 'restriction of every document', 'replacement of people'], 0, 'The scenario should apply Knowledge management as capture, sharing and application of organisational knowledge.'), ('In a strategic scenario, which statement shows the strongest understanding of Tacit knowledge?', ['personal know-how difficult to codify', 'a published procedure', 'a database table', 'a legal filing'], 0, 'The scenario should apply Tacit knowledge as personal know-how difficult to codify.'), ('In a strategic scenario, which statement shows the strongest understanding of ERP?', ['integration of core processes and data across functions', 'creation of data silos', 'removal of controls', 'website hosting only'], 0, 'The scenario should apply ERP as integration of core processes and data across functions.'), ('In a strategic scenario, which statement shows the strongest understanding of Data governance?', ['ownership, quality, access, security and retention rules', 'font standards only', 'server price only', 'marketing use only'], 0, 'The scenario should apply Data governance as ownership, quality, access, security and retention rules.')]}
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
