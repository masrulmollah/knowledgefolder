import streamlit as st
st.set_page_config(page_title='Chapter 10 Quiz - Managing Financial Risk: Overseas Trade',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 10: Managing Financial Risk: Overseas Trade')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Transaction exposure arises from:', ['Contracted foreign-currency cash flows', 'Consolidating foreign subsidiaries only', 'Domestic inflation only', 'Local inventory counting'], 0, 'Transaction exposure concerns foreign-currency receivables and payables.'), ('A forward exchange contract:', ['Fixes an exchange rate for a future transaction', 'Creates a share option', 'Fixes an interest coupon only', 'Eliminates the underlying trade'], 0, 'A forward locks the domestic-currency value.'), ('A currency option gives the holder:', ['A right but not an obligation to exchange at a specified rate', 'A mandatory exchange in every case', 'Ownership of a bank', 'A fixed dividend'], 0, 'The option preserves favourable movements while protecting against adverse ones.'), ('Leading a foreign-currency payment means:', ['Paying earlier than originally due', 'Delaying payment', 'Cancelling the invoice', 'Borrowing equity'], 0, 'Leading accelerates settlement.')], 'Medium': [('A Bangladesh exporter will receive USD and fears USD depreciation against BDT. A suitable hedge is to:', ['Sell USD forward', 'Buy USD forward', 'Buy BDT debt only', 'Delay invoicing indefinitely'], 0, 'The exporter can lock the BDT proceeds by selling the future USD receipt.'), ('Money-market hedging of a foreign-currency receivable generally involves:', ['Borrowing foreign currency now, converting it, then repaying with the receipt', 'Buying shares', 'Ignoring interest rates', 'Paying the customer'], 0, 'The future receipt is used to settle the foreign-currency borrowing.'), ('A call option on foreign currency is suitable for an importer that:', ['May need to buy foreign currency and fears it will strengthen', 'Will receive foreign currency', 'Wants to issue debt', 'Faces no uncertainty'], 0, 'The call protects the cost of purchasing foreign currency.'), ('Translation exposure mainly affects:', ['Reported group values when foreign operations are consolidated', 'Cash settlement of one invoice only', 'Domestic interest payments', 'Inventory quantities'], 0, 'Exchange movements alter translated financial statement amounts.')], 'Hard': [('An uncertain foreign bid may not succeed. Why may an option be preferable to a forward?', ['The option protects if the exposure arises but can lapse if it does not', 'A forward has no obligation', 'Options have no premium', 'Options guarantee the contract'], 0, 'Options suit contingent exposures because exercise is optional.'), ('A company invoices exports in its home currency. What is the commercial trade-off?', ['It transfers FX risk to customers but may weaken competitiveness', 'It eliminates all risk for both parties', 'It guarantees higher demand', 'It creates only translation exposure'], 0, 'Risk transfer can affect price attractiveness and customer willingness.'), ('A forward rate is primarily derived from:', ['Spot rate adjusted for the interest-rate differential', 'Expected inflation only', 'Historic average rate', "Management's target rate"], 0, 'Covered interest parity links forward points to interest differentials.'), ('After hedging a USD receipt with a forward, which risk can still remain?', ['Customer credit and timing mismatch risk', 'No risk of any kind', 'Only share-price risk', 'The receivable becomes equity'], 0, 'The currency rate may be fixed while performance and timing risks remain.')]}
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
