import streamlit as st
import random
st.set_page_config(page_title='Chapter 8 Quiz - Financial Instruments',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 8: Financial Instruments')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Financial asset?', ['cash, an equity instrument of another entity, or a contractual right meeting IAS 32', 'physical inventory', 'prepaid insurance only', 'PPE'], 0, 'Financial asset means cash, an equity instrument of another entity, or a contractual right meeting IAS 32.'), ('What best describes Amortised cost asset?', ['a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest', 'every equity investment', 'inventory held for sale', 'all derivatives'], 0, 'Amortised cost asset means a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest.'), ('What best describes Expected credit loss?', ['a probability-weighted estimate of credit losses', 'historic bad debt only', 'a cash reserve without measurement', 'market risk premium'], 0, 'Expected credit loss means a probability-weighted estimate of credit losses.'), ('What best describes Derivative?', ['an instrument whose value changes with an underlying and normally requires little initial investment', 'ordinary inventory', 'prepaid rent', 'share capital issued'], 0, 'Derivative means an instrument whose value changes with an underlying and normally requires little initial investment.')], 'Medium': [('Which treatment correctly applies Financial asset?', ['cash, an equity instrument of another entity, or a contractual right meeting IAS 32', 'physical inventory', 'prepaid insurance only', 'PPE'], 0, 'The correct treatment is cash, an equity instrument of another entity, or a contractual right meeting IAS 32.'), ('Which treatment correctly applies Amortised cost asset?', ['a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest', 'every equity investment', 'inventory held for sale', 'all derivatives'], 0, 'The correct treatment is a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest.'), ('Which treatment correctly applies Expected credit loss?', ['a probability-weighted estimate of credit losses', 'historic bad debt only', 'a cash reserve without measurement', 'market risk premium'], 0, 'The correct treatment is a probability-weighted estimate of credit losses.'), ('Which treatment correctly applies Derivative?', ['an instrument whose value changes with an underlying and normally requires little initial investment', 'ordinary inventory', 'prepaid rent', 'share capital issued'], 0, 'The correct treatment is an instrument whose value changes with an underlying and normally requires little initial investment.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Financial asset?', ['cash, an equity instrument of another entity, or a contractual right meeting IAS 32', 'physical inventory', 'prepaid insurance only', 'PPE'], 0, 'Apply Financial asset as follows: cash, an equity instrument of another entity, or a contractual right meeting IAS 32.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Amortised cost asset?', ['a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest', 'every equity investment', 'inventory held for sale', 'all derivatives'], 0, 'Apply Amortised cost asset as follows: a qualifying debt instrument held to collect contractual cash flows that are solely principal and interest.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Expected credit loss?', ['a probability-weighted estimate of credit losses', 'historic bad debt only', 'a cash reserve without measurement', 'market risk premium'], 0, 'Apply Expected credit loss as follows: a probability-weighted estimate of credit losses.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Derivative?', ['an instrument whose value changes with an underlying and normally requires little initial investment', 'ordinary inventory', 'prepaid rent', 'share capital issued'], 0, 'Apply Derivative as follows: an instrument whose value changes with an underlying and normally requires little initial investment.')]}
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
