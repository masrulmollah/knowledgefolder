import streamlit as st
st.set_page_config(page_title='Chapter 9 Quiz - Managing Financial Risk: Interest Rate and Other Risks',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 9: Managing Financial Risk: Interest Rate and Other Risks')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Interest-rate risk arises when changes in rates affect:', ['Financing costs or investment returns', 'Only inventory count', 'Only tax filing', 'Only share certificates'], 0, 'Rate changes affect variable borrowing and investment values.'), ('A forward rate agreement is used to:', ['Fix an interest rate for a future borrowing or deposit period', 'Buy shares', 'Insure inventory', 'Translate accounts'], 0, 'An FRA locks a future interest differential.'), ('An interest-rate cap protects a borrower against:', ['Rates rising above a ceiling', 'Rates falling below a floor', 'Exchange depreciation only', 'Credit default only'], 0, 'A cap limits the maximum effective borrowing rate.'), ('Counterparty risk is the risk that:', ['The other party fails to perform', 'Interest rates do not change', 'Sales exceed forecast', 'Inventory is obsolete'], 0, 'Counterparty failure can cause financial loss.')], 'Medium': [('A company with floating-rate debt fears rising rates. Which hedge is directionally appropriate?', ['Buy an interest-rate cap', 'Buy an interest-rate floor', 'Increase floating exposure', 'Receive fixed and pay floating swap'], 0, "A cap limits the borrower's exposure to rising rates."), ('A borrower enters a pay-fixed, receive-floating swap. This tends to convert:', ['Floating-rate debt to fixed-rate exposure', 'Fixed debt to floating', 'Equity to debt', 'Foreign currency to domestic currency'], 0, 'Floating receipts offset floating interest while fixed swap payments remain.'), ('A floor is particularly useful to:', ['Protect an investor against falling interest receipts', 'Protect a borrower against rising rates', 'Fix an exchange rate', 'Eliminate credit risk'], 0, 'A floor establishes a minimum interest rate.'), ('Duration is mainly a measure of:', ["Sensitivity of a bond's price to interest-rate changes", 'Probability of default only', 'Dividend growth', 'FX translation'], 0, 'Higher duration generally means greater price sensitivity.')], 'Hard': [('A company will borrow in three months and fears rate increases. Why might an FRA be preferred to an option?', ['It can lock the rate without an upfront option premium, but removes benefit from favourable falls', 'It preserves all upside for free', 'It has no counterparty risk', 'It guarantees loan approval'], 0, 'An FRA creates certainty but normally sacrifices favourable movements.'), ('Why might an exchange-traded interest-rate future create basis risk?', ['The futures contract may not perfectly match amount, timing or reference rate', 'The contract has no market price', 'It eliminates all uncertainty', 'It is custom-made'], 0, 'Standardised contracts can mismatch the exposure.'), ('A cap consists economically of:', ['A series of interest-rate call options or caplets', 'A fixed-rate bond', 'A currency forward', 'Ordinary shares'], 0, 'Each caplet pays when the reference rate exceeds the strike.'), ('Which risk remains after perfectly fixing the benchmark rate on a bank loan?', ['Credit spread, liquidity and operational risks may remain', 'All financial risk disappears', 'Currency risk always disappears', 'Business risk becomes zero'], 0, 'A hedge normally addresses a defined rate exposure, not every risk.')]}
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
