import streamlit as st
import random
st.set_page_config(page_title='Chapter 12 Quiz - Consolidated Statements of Financial Performance',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 12: Consolidated Statements of Financial Performance')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Consolidated revenue?', ['parent and subsidiary revenue with intragroup sales eliminated', 'parent revenue only', 'gross group billings including internal sales', 'cash receipts only'], 0, 'Consolidated revenue means parent and subsidiary revenue with intragroup sales eliminated.'), ('What best describes NCI profit allocation?', ['the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders', 'all parent profit', 'goodwill only', 'intragroup dividends'], 0, 'NCI profit allocation means the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders.'), ('What best describes Mid-year acquisition?', ['consolidation of subsidiary results from the date control is obtained', 'full-year consolidation automatically', 'no consolidation until year end', 'equity accounting'], 0, 'Mid-year acquisition means consolidation of subsidiary results from the date control is obtained.'), ('What best describes Unrealised profit adjustment?', ['removing profit included in closing inventory from intragroup trading', 'adding internal margin twice', 'recognising a dividend', 'reducing share capital'], 0, 'Unrealised profit adjustment means removing profit included in closing inventory from intragroup trading.')], 'Medium': [('Which treatment correctly applies Consolidated revenue?', ['parent and subsidiary revenue with intragroup sales eliminated', 'parent revenue only', 'gross group billings including internal sales', 'cash receipts only'], 0, 'The correct treatment is parent and subsidiary revenue with intragroup sales eliminated.'), ('Which treatment correctly applies NCI profit allocation?', ['the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders', 'all parent profit', 'goodwill only', 'intragroup dividends'], 0, 'The correct treatment is the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders.'), ('Which treatment correctly applies Mid-year acquisition?', ['consolidation of subsidiary results from the date control is obtained', 'full-year consolidation automatically', 'no consolidation until year end', 'equity accounting'], 0, 'The correct treatment is consolidation of subsidiary results from the date control is obtained.'), ('Which treatment correctly applies Unrealised profit adjustment?', ['removing profit included in closing inventory from intragroup trading', 'adding internal margin twice', 'recognising a dividend', 'reducing share capital'], 0, 'The correct treatment is removing profit included in closing inventory from intragroup trading.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Consolidated revenue?', ['parent and subsidiary revenue with intragroup sales eliminated', 'parent revenue only', 'gross group billings including internal sales', 'cash receipts only'], 0, 'Apply Consolidated revenue as follows: parent and subsidiary revenue with intragroup sales eliminated.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of NCI profit allocation?', ['the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders', 'all parent profit', 'goodwill only', 'intragroup dividends'], 0, 'Apply NCI profit allocation as follows: the portion of subsidiary post-acquisition profit attributable to non-controlling shareholders.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Mid-year acquisition?', ['consolidation of subsidiary results from the date control is obtained', 'full-year consolidation automatically', 'no consolidation until year end', 'equity accounting'], 0, 'Apply Mid-year acquisition as follows: consolidation of subsidiary results from the date control is obtained.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Unrealised profit adjustment?', ['removing profit included in closing inventory from intragroup trading', 'adding internal margin twice', 'recognising a dividend', 'reducing share capital'], 0, 'Apply Unrealised profit adjustment as follows: removing profit included in closing inventory from intragroup trading.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="level")
questions=QUESTION_BANK[level]
if "quiz_level" not in st.session_state or st.session_state.quiz_level!=level:
    st.session_state.quiz_level=level
    st.session_state.answers={}
    st.session_state.submitted=False
c1,c2,c3=st.columns(3)
c1.metric("Questions",len(questions));c2.metric("Level",level);c3.metric("Pass mark","70%")
st.progress({"Easy":0.33,"Medium":0.66,"Hard":1.0}[level])
with st.form("quiz_form"):
    for i,q in enumerate(questions,start=1):
        prompt,options,correct,explanation=q
        st.markdown(f"### {i}. {prompt}")
        current=st.session_state.answers.get(i)
        selected_index=options.index(current) if current in options else None
        choice=st.radio("Select one answer",options,index=selected_index,key=f"q_{level}_{i}")
        st.session_state.answers[i]=choice
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted: st.session_state.submitted=True
if st.session_state.submitted:
    score=sum(1 for i,q in enumerate(questions,start=1) if st.session_state.answers.get(i)==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.divider();st.markdown("## Results")
    r1,r2,r3=st.columns(3)
    r1.metric("Score",f"{score} / {len(questions)}");r2.metric("Percentage",f"{pct}%");r3.metric("Status","Pass" if pct>=70 else "Review & retry")
    if pct>=70: st.success("Well done. You reached the pass mark.")
    else: st.warning("Review the explanations below and try again.")
    for i,q in enumerate(questions,start=1):
        answer=st.session_state.answers.get(i);right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if answer==right else 'Review'}",expanded=answer!=right):
            st.write(f"**Your answer:** {answer or 'Not answered'}");st.write(f"**Correct answer:** {right}");st.info(q[3])
if st.button("Reset this level",use_container_width=True):
    for i in range(1,len(questions)+1): st.session_state.pop(f"q_{level}_{i}",None)
    st.session_state.answers={};st.session_state.submitted=False;st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Financial Accounting and Reporting study material. Refer to current IFRS Standards for professional work.")
