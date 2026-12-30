import streamlit as st
import random
st.set_page_config(page_title='Chapter 3 Quiz - Reporting Financial Performance',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 3: Reporting Financial Performance')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Profit or loss?', ['income less expenses recognised outside other comprehensive income', 'cash receipts less cash payments only', 'assets less liabilities', 'share capital plus reserves'], 0, 'Profit or loss means income less expenses recognised outside other comprehensive income.'), ('What best describes Other comprehensive income?', ['specified income and expenses recognised outside profit or loss', 'all revenue', 'all dividends', 'all cash flows'], 0, 'Other comprehensive income means specified income and expenses recognised outside profit or loss.'), ('What best describes Earnings per share?', ['profit attributable to ordinary shareholders divided by weighted average ordinary shares', 'revenue divided by shares', 'cash divided by debt', 'assets divided by employees'], 0, 'Earnings per share means profit attributable to ordinary shareholders divided by weighted average ordinary shares.'), ('What best describes Accounting estimate change?', ['a prospective revision arising from new information or developments', 'a prior-period error corrected retrospectively', 'a policy always changed retrospectively', 'a cash-flow reclassification'], 0, 'Accounting estimate change means a prospective revision arising from new information or developments.')], 'Medium': [('Which treatment correctly applies Profit or loss?', ['income less expenses recognised outside other comprehensive income', 'cash receipts less cash payments only', 'assets less liabilities', 'share capital plus reserves'], 0, 'The correct treatment is income less expenses recognised outside other comprehensive income.'), ('Which treatment correctly applies Other comprehensive income?', ['specified income and expenses recognised outside profit or loss', 'all revenue', 'all dividends', 'all cash flows'], 0, 'The correct treatment is specified income and expenses recognised outside profit or loss.'), ('Which treatment correctly applies Earnings per share?', ['profit attributable to ordinary shareholders divided by weighted average ordinary shares', 'revenue divided by shares', 'cash divided by debt', 'assets divided by employees'], 0, 'The correct treatment is profit attributable to ordinary shareholders divided by weighted average ordinary shares.'), ('Which treatment correctly applies Accounting estimate change?', ['a prospective revision arising from new information or developments', 'a prior-period error corrected retrospectively', 'a policy always changed retrospectively', 'a cash-flow reclassification'], 0, 'The correct treatment is a prospective revision arising from new information or developments.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Profit or loss?', ['income less expenses recognised outside other comprehensive income', 'cash receipts less cash payments only', 'assets less liabilities', 'share capital plus reserves'], 0, 'Apply Profit or loss as follows: income less expenses recognised outside other comprehensive income.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Other comprehensive income?', ['specified income and expenses recognised outside profit or loss', 'all revenue', 'all dividends', 'all cash flows'], 0, 'Apply Other comprehensive income as follows: specified income and expenses recognised outside profit or loss.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Earnings per share?', ['profit attributable to ordinary shareholders divided by weighted average ordinary shares', 'revenue divided by shares', 'cash divided by debt', 'assets divided by employees'], 0, 'Apply Earnings per share as follows: profit attributable to ordinary shareholders divided by weighted average ordinary shares.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Accounting estimate change?', ['a prospective revision arising from new information or developments', 'a prior-period error corrected retrospectively', 'a policy always changed retrospectively', 'a cash-flow reclassification'], 0, 'Apply Accounting estimate change as follows: a prospective revision arising from new information or developments.')]}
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
