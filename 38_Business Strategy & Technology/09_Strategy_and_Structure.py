import streamlit as st
st.set_page_config(page_title='Chapter 9: Strategy and Structure',page_icon="📘",layout="wide")
st.title("📘 Business Strategy & Technology Quiz")
st.subheader('Chapter 9: Strategy and Structure')
QUESTION_BANK={'Easy': [('What best describes Functional structure?', ['grouping activities by specialist function', 'grouping only by project', 'removing reporting lines', 'grouping only by customer'], 0, 'Functional structure means grouping activities by specialist function.'), ('What best describes Matrix structure?', ['dual grouping, often by function and product or project', 'one reporting line only', 'no authority', 'one geographic unit'], 0, 'Matrix structure means dual grouping, often by function and product or project.'), ('What best describes Decentralisation?', ['delegating decision authority to lower levels', 'moving every decision to head office', 'removing accountability', 'outsourcing all work'], 0, 'Decentralisation means delegating decision authority to lower levels.'), ('What best describes Shared services?', ['consolidating common support activities', 'duplicating every process locally', 'removing service measures', 'replacing business strategy'], 0, 'Shared services means consolidating common support activities.')], 'Medium': [('A manager needs to apply Functional structure. Which interpretation is correct?', ['grouping activities by specialist function', 'grouping only by project', 'removing reporting lines', 'grouping only by customer'], 0, 'Applied correctly, Functional structure means grouping activities by specialist function.'), ('A manager needs to apply Matrix structure. Which interpretation is correct?', ['dual grouping, often by function and product or project', 'one reporting line only', 'no authority', 'one geographic unit'], 0, 'Applied correctly, Matrix structure means dual grouping, often by function and product or project.'), ('A manager needs to apply Decentralisation. Which interpretation is correct?', ['delegating decision authority to lower levels', 'moving every decision to head office', 'removing accountability', 'outsourcing all work'], 0, 'Applied correctly, Decentralisation means delegating decision authority to lower levels.'), ('A manager needs to apply Shared services. Which interpretation is correct?', ['consolidating common support activities', 'duplicating every process locally', 'removing service measures', 'replacing business strategy'], 0, 'Applied correctly, Shared services means consolidating common support activities.')], 'Hard': [('In a strategic scenario, which statement shows the strongest understanding of Functional structure?', ['grouping activities by specialist function', 'grouping only by project', 'removing reporting lines', 'grouping only by customer'], 0, 'The scenario should apply Functional structure as grouping activities by specialist function.'), ('In a strategic scenario, which statement shows the strongest understanding of Matrix structure?', ['dual grouping, often by function and product or project', 'one reporting line only', 'no authority', 'one geographic unit'], 0, 'The scenario should apply Matrix structure as dual grouping, often by function and product or project.'), ('In a strategic scenario, which statement shows the strongest understanding of Decentralisation?', ['delegating decision authority to lower levels', 'moving every decision to head office', 'removing accountability', 'outsourcing all work'], 0, 'The scenario should apply Decentralisation as delegating decision authority to lower levels.'), ('In a strategic scenario, which statement shows the strongest understanding of Shared services?', ['consolidating common support activities', 'duplicating every process locally', 'removing service measures', 'replacing business strategy'], 0, 'The scenario should apply Shared services as consolidating common support activities.')]}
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
