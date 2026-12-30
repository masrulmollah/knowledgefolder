import streamlit as st
st.set_page_config(page_title='Chapter 4 Quiz - Sources of Finance',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 4: Sources of Finance')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Which is an internal source of finance?', ['Retained earnings', 'Bank loan', 'Bond issue', 'Rights issue'], 0, 'Retained earnings arise within the business.'), ('A bank overdraft is usually most suitable for:', ['Permanent acquisition funding', 'Short-term fluctuating working capital', 'Financing a 20-year project', 'Issuing shares'], 1, 'Overdrafts are flexible short-term finance.'), ('Trade credit is finance provided by:', ['Suppliers allowing delayed payment', 'Shareholders buying shares', 'Government taxation', 'Customers paying cash'], 0, 'Supplier payment terms provide short-term finance.'), ('A lease enables a business to:', ['Use an asset without buying it outright initially', 'Issue equity', 'Eliminate all obligations', 'Receive free assets'], 0, 'Leasing separates use of the asset from immediate ownership funding.')], 'Medium': [('Which feature is normally associated with debt rather than equity?', ['Discretionary dividend', 'Contractual interest and repayment', 'Voting ownership rights', 'Permanent capital with no maturity'], 1, 'Debt normally carries contractual servicing obligations.'), ('Why may a rights issue be attractive to existing shareholders?', ['It allows them to maintain their ownership proportion', 'It eliminates dilution automatically without participation', 'It creates no issue costs', 'It guarantees price increases'], 0, 'Shareholders can subscribe in proportion to existing holdings.'), ('Which source best matches a long-life infrastructure asset?', ['Overnight overdraft', 'Long-term debt or equity', 'Trade credit only', 'Customer refunds'], 1, "The financing term should broadly match the asset's economic life."), ('Invoice discounting raises finance against:', ['Trade receivables', 'Inventory only', 'PPE only', 'Ordinary shares'], 0, 'Receivables are used to obtain earlier cash.')], 'Hard': [('A profitable fast-growing company has little available cash because receivables are rising. Which source directly addresses this issue?', ['Invoice discounting or factoring', 'A stock dividend', 'Writing off PPE', 'Reducing depreciation'], 0, 'Receivables finance converts outstanding invoices into earlier liquidity.'), ('A company needs specialist equipment that may become obsolete quickly. Which financing feature is most useful?', ['Flexible leasing arrangement', 'Permanent equity only', 'Long-dated irredeemable debt only', 'Supplier prepayment'], 0, 'Leasing may reduce large upfront commitment and offer flexibility.'), ('Why can excessive short-term borrowing create refinancing risk?', ['Facilities may expire before long-term assets generate sufficient cash', 'Short-term interest is always zero', 'It increases share capital', 'It removes liquidity risk'], 0, 'Maturity mismatch can force renewal under adverse conditions.'), ('A lender requires collateral and covenants. What is the likely trade-off?', ['Potentially lower funding cost but reduced financial flexibility', 'Higher voting rights for shareholders', 'No monitoring', 'Guaranteed project success'], 0, 'Security and covenants protect the lender but constrain the borrower.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="difficulty")
questions=QUESTION_BANK[level]
if st.session_state.get("active_level")!=level:
    st.session_state.active_level=level
    st.session_state.submitted=False
    st.session_state.pop("saved_answers",None)
c1,c2,c3=st.columns(3)
c1.metric("Questions",len(questions));c2.metric("Level",level);c3.metric("Pass mark","70%")
st.progress({"Easy":0.33,"Medium":0.66,"Hard":1.0}[level])
with st.form("quiz_"+level):
    answers=[]
    for i,(prompt,options,correct,explanation) in enumerate(questions,1):
        st.markdown(f"### {i}. {prompt}")
        answers.append(st.radio("Select one answer",options,index=None,key=f"{level}_q{i}"))
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted:
    st.session_state.submitted=True
    st.session_state.saved_level=level
    st.session_state.saved_answers=answers
if st.session_state.get("submitted") and st.session_state.get("saved_level")==level:
    saved=st.session_state.saved_answers
    score=sum(1 for ans,q in zip(saved,questions) if ans==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.divider();st.markdown("## Results")
    a,b,c=st.columns(3)
    a.metric("Score",f"{score}/{len(questions)}");b.metric("Percentage",f"{pct}%");c.metric("Status","Pass" if pct>=70 else "Review & retry")
    if pct>=70:st.success("Well done. You reached the pass mark.")
    else:st.warning("Review the explanations and retry this level.")
    for i,(ans,q) in enumerate(zip(saved,questions),1):
        right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if ans==right else 'Review'}",expanded=ans!=right):
            st.write("Your answer:",ans or "Not answered");st.write("Correct answer:",right);st.info(q[3])
if st.button("Reset current level",use_container_width=True):
    for i in range(1,len(questions)+1):st.session_state.pop(f"{level}_q{i}",None)
    st.session_state.submitted=False;st.session_state.pop("saved_answers",None);st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Financial Management study material.")
