import streamlit as st
import random
st.set_page_config(page_title='Chapter 15 Quiz - Group Statement of Cash Flows',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 15: Group Statement of Cash Flows')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Operating activities?', ['principal revenue-producing activities and activities not investing or financing', 'purchase of PPE only', 'share issues only', 'loan repayments only'], 0, 'Operating activities means principal revenue-producing activities and activities not investing or financing.'), ('What best describes Investing activities?', ['acquisition and disposal of long-term assets and investments not cash equivalents', 'customer receipts only', 'salary payments only', 'dividend declarations only'], 0, 'Investing activities means acquisition and disposal of long-term assets and investments not cash equivalents.'), ('What best describes Financing activities?', ['transactions changing equity and borrowings', 'inventory purchases', 'depreciation', 'credit sales'], 0, 'Financing activities means transactions changing equity and borrowings.'), ('What best describes Acquisition cash flow?', ['cash consideration paid for a subsidiary, net of cash acquired, shown as investing', 'operating revenue', 'financing dividend', 'non-cash OCI only'], 0, 'Acquisition cash flow means cash consideration paid for a subsidiary, net of cash acquired, shown as investing.')], 'Medium': [('Which treatment correctly applies Operating activities?', ['principal revenue-producing activities and activities not investing or financing', 'purchase of PPE only', 'share issues only', 'loan repayments only'], 0, 'The correct treatment is principal revenue-producing activities and activities not investing or financing.'), ('Which treatment correctly applies Investing activities?', ['acquisition and disposal of long-term assets and investments not cash equivalents', 'customer receipts only', 'salary payments only', 'dividend declarations only'], 0, 'The correct treatment is acquisition and disposal of long-term assets and investments not cash equivalents.'), ('Which treatment correctly applies Financing activities?', ['transactions changing equity and borrowings', 'inventory purchases', 'depreciation', 'credit sales'], 0, 'The correct treatment is transactions changing equity and borrowings.'), ('Which treatment correctly applies Acquisition cash flow?', ['cash consideration paid for a subsidiary, net of cash acquired, shown as investing', 'operating revenue', 'financing dividend', 'non-cash OCI only'], 0, 'The correct treatment is cash consideration paid for a subsidiary, net of cash acquired, shown as investing.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Operating activities?', ['principal revenue-producing activities and activities not investing or financing', 'purchase of PPE only', 'share issues only', 'loan repayments only'], 0, 'Apply Operating activities as follows: principal revenue-producing activities and activities not investing or financing.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Investing activities?', ['acquisition and disposal of long-term assets and investments not cash equivalents', 'customer receipts only', 'salary payments only', 'dividend declarations only'], 0, 'Apply Investing activities as follows: acquisition and disposal of long-term assets and investments not cash equivalents.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Financing activities?', ['transactions changing equity and borrowings', 'inventory purchases', 'depreciation', 'credit sales'], 0, 'Apply Financing activities as follows: transactions changing equity and borrowings.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Acquisition cash flow?', ['cash consideration paid for a subsidiary, net of cash acquired, shown as investing', 'operating revenue', 'financing dividend', 'non-cash OCI only'], 0, 'Apply Acquisition cash flow as follows: cash consideration paid for a subsidiary, net of cash acquired, shown as investing.')]}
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
