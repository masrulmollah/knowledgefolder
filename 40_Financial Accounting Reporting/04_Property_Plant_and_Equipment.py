import streamlit as st
import random
st.set_page_config(page_title='Chapter 4 Quiz - Property Plant and Equipment',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 4: Property Plant and Equipment')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes PPE recognition?', ['probable future benefits and reliably measurable cost', 'management intention only', 'cash payment only', 'legal title in every case'], 0, 'PPE recognition means probable future benefits and reliably measurable cost.'), ('What best describes Depreciation?', ['systematic allocation of depreciable amount over useful life', 'market valuation each year', 'cash replacement reserve', 'impairment only'], 0, 'Depreciation means systematic allocation of depreciable amount over useful life.'), ('What best describes Component accounting?', ['separate depreciation of significant parts with different useful lives', 'one rate for all assets', 'expense of all components immediately', 'valuation without depreciation'], 0, 'Component accounting means separate depreciation of significant parts with different useful lives.'), ('What best describes Revaluation increase?', ['generally recognised in OCI and accumulated in revaluation surplus', 'always revenue', 'always cash flow', 'always retained earnings directly'], 0, 'Revaluation increase means generally recognised in OCI and accumulated in revaluation surplus.')], 'Medium': [('Which treatment correctly applies PPE recognition?', ['probable future benefits and reliably measurable cost', 'management intention only', 'cash payment only', 'legal title in every case'], 0, 'The correct treatment is probable future benefits and reliably measurable cost.'), ('Which treatment correctly applies Depreciation?', ['systematic allocation of depreciable amount over useful life', 'market valuation each year', 'cash replacement reserve', 'impairment only'], 0, 'The correct treatment is systematic allocation of depreciable amount over useful life.'), ('Which treatment correctly applies Component accounting?', ['separate depreciation of significant parts with different useful lives', 'one rate for all assets', 'expense of all components immediately', 'valuation without depreciation'], 0, 'The correct treatment is separate depreciation of significant parts with different useful lives.'), ('Which treatment correctly applies Revaluation increase?', ['generally recognised in OCI and accumulated in revaluation surplus', 'always revenue', 'always cash flow', 'always retained earnings directly'], 0, 'The correct treatment is generally recognised in OCI and accumulated in revaluation surplus.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of PPE recognition?', ['probable future benefits and reliably measurable cost', 'management intention only', 'cash payment only', 'legal title in every case'], 0, 'Apply PPE recognition as follows: probable future benefits and reliably measurable cost.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Depreciation?', ['systematic allocation of depreciable amount over useful life', 'market valuation each year', 'cash replacement reserve', 'impairment only'], 0, 'Apply Depreciation as follows: systematic allocation of depreciable amount over useful life.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Component accounting?', ['separate depreciation of significant parts with different useful lives', 'one rate for all assets', 'expense of all components immediately', 'valuation without depreciation'], 0, 'Apply Component accounting as follows: separate depreciation of significant parts with different useful lives.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Revaluation increase?', ['generally recognised in OCI and accumulated in revaluation surplus', 'always revenue', 'always cash flow', 'always retained earnings directly'], 0, 'Apply Revaluation increase as follows: generally recognised in OCI and accumulated in revaluation surplus.')]}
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
