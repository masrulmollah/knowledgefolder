import streamlit as st
st.set_page_config(page_title='Chapter 6: Strategic Capability',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 6: Strategic Capability')
QUESTION_BANK={'Easy': [('What best describes VRIO?', ['value, rarity, imitability and organisation', 'volume, risk, income and output', 'vision, return, investment and operations', 'value, revenue, interest and ownership'], 0, 'VRIO means value, rarity, imitability and organisation.'), ('What best describes Core competence?', ['a hard-to-copy capability supporting customer value', 'a common purchased input', 'a tax rule', 'a temporary journal'], 0, 'Core competence means a hard-to-copy capability supporting customer value.'), ('What best describes Value chain?', ['activities that create and support customer value', 'only financial statements', 'only external forces', 'only stakeholder objectives'], 0, 'Value chain means activities that create and support customer value.'), ('What best describes Benchmarking?', ['comparison with suitable reference performance or practice', 'guaranteed leadership', 'removal of controls', 'avoidance of learning'], 0, 'Benchmarking means comparison with suitable reference performance or practice.')], 'Medium': [('A manager needs to apply VRIO. Which interpretation is correct?', ['value, rarity, imitability and organisation', 'volume, risk, income and output', 'vision, return, investment and operations', 'value, revenue, interest and ownership'], 0, 'Applied correctly, VRIO means value, rarity, imitability and organisation.'), ('A manager needs to apply Core competence. Which interpretation is correct?', ['a hard-to-copy capability supporting customer value', 'a common purchased input', 'a tax rule', 'a temporary journal'], 0, 'Applied correctly, Core competence means a hard-to-copy capability supporting customer value.'), ('A manager needs to apply Value chain. Which interpretation is correct?', ['activities that create and support customer value', 'only financial statements', 'only external forces', 'only stakeholder objectives'], 0, 'Applied correctly, Value chain means activities that create and support customer value.'), ('A manager needs to apply Benchmarking. Which interpretation is correct?', ['comparison with suitable reference performance or practice', 'guaranteed leadership', 'removal of controls', 'avoidance of learning'], 0, 'Applied correctly, Benchmarking means comparison with suitable reference performance or practice.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of VRIO?', ['value, rarity, imitability and organisation', 'volume, risk, income and output', 'vision, return, investment and operations', 'value, revenue, interest and ownership'], 0, 'The scenario should apply VRIO as value, rarity, imitability and organisation.'), ('In a strategic scenario, which statement shows the strongest understanding of Core competence?', ['a hard-to-copy capability supporting customer value', 'a common purchased input', 'a tax rule', 'a temporary journal'], 0, 'The scenario should apply Core competence as a hard-to-copy capability supporting customer value.'), ('In a strategic scenario, which statement shows the strongest understanding of Value chain?', ['activities that create and support customer value', 'only financial statements', 'only external forces', 'only stakeholder objectives'], 0, 'The scenario should apply Value chain as activities that create and support customer value.'), ('In a strategic scenario, which statement shows the strongest understanding of Benchmarking?', ['comparison with suitable reference performance or practice', 'guaranteed leadership', 'removal of controls', 'avoidance of learning'], 0, 'The scenario should apply Benchmarking as comparison with suitable reference performance or practice.')]}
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
