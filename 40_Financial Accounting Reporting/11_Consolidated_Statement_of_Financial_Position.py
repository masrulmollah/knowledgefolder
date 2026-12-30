import streamlit as st
import random
st.set_page_config(page_title='Chapter 11 Quiz - Consolidated Statement of Financial Position',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 11: Consolidated Statement of Financial Position')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Consolidation adjustment?', ['combining like items and eliminating intragroup balances and transactions', 'adding only parent balances', 'retaining all intragroup receivables', 'using subsidiary book value without adjustments'], 0, 'Consolidation adjustment means combining like items and eliminating intragroup balances and transactions.'), ('What best describes Fair value adjustment?', ['bringing identifiable subsidiary net assets to acquisition-date fair value', 'revaluing parent share capital', 'recognising group cash flows', 'eliminating all assets'], 0, 'Fair value adjustment means bringing identifiable subsidiary net assets to acquisition-date fair value.'), ('What best describes Unrealised intragroup profit?', ['profit eliminated until the related asset is sold outside the group', 'profit always retained', 'a cash receipt', 'a dividend only'], 0, 'Unrealised intragroup profit means profit eliminated until the related asset is sold outside the group.'), ('What best describes Post-acquisition reserves?', ['subsidiary reserve movements arising after the parent obtained control', 'all historic reserves', 'parent share capital', 'consideration transferred'], 0, 'Post-acquisition reserves means subsidiary reserve movements arising after the parent obtained control.')], 'Medium': [('Which treatment correctly applies Consolidation adjustment?', ['combining like items and eliminating intragroup balances and transactions', 'adding only parent balances', 'retaining all intragroup receivables', 'using subsidiary book value without adjustments'], 0, 'The correct treatment is combining like items and eliminating intragroup balances and transactions.'), ('Which treatment correctly applies Fair value adjustment?', ['bringing identifiable subsidiary net assets to acquisition-date fair value', 'revaluing parent share capital', 'recognising group cash flows', 'eliminating all assets'], 0, 'The correct treatment is bringing identifiable subsidiary net assets to acquisition-date fair value.'), ('Which treatment correctly applies Unrealised intragroup profit?', ['profit eliminated until the related asset is sold outside the group', 'profit always retained', 'a cash receipt', 'a dividend only'], 0, 'The correct treatment is profit eliminated until the related asset is sold outside the group.'), ('Which treatment correctly applies Post-acquisition reserves?', ['subsidiary reserve movements arising after the parent obtained control', 'all historic reserves', 'parent share capital', 'consideration transferred'], 0, 'The correct treatment is subsidiary reserve movements arising after the parent obtained control.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Consolidation adjustment?', ['combining like items and eliminating intragroup balances and transactions', 'adding only parent balances', 'retaining all intragroup receivables', 'using subsidiary book value without adjustments'], 0, 'Apply Consolidation adjustment as follows: combining like items and eliminating intragroup balances and transactions.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Fair value adjustment?', ['bringing identifiable subsidiary net assets to acquisition-date fair value', 'revaluing parent share capital', 'recognising group cash flows', 'eliminating all assets'], 0, 'Apply Fair value adjustment as follows: bringing identifiable subsidiary net assets to acquisition-date fair value.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Unrealised intragroup profit?', ['profit eliminated until the related asset is sold outside the group', 'profit always retained', 'a cash receipt', 'a dividend only'], 0, 'Apply Unrealised intragroup profit as follows: profit eliminated until the related asset is sold outside the group.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Post-acquisition reserves?', ['subsidiary reserve movements arising after the parent obtained control', 'all historic reserves', 'parent share capital', 'consideration transferred'], 0, 'Apply Post-acquisition reserves as follows: subsidiary reserve movements arising after the parent obtained control.')]}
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
