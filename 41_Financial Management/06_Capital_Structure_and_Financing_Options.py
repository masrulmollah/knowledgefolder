import streamlit as st
st.set_page_config(page_title='Chapter 6 Quiz - Capital Structure and Financing Options',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 6: Capital Structure and Financing Options')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Financial gearing describes the relationship between:', ['Debt and equity finance', 'Revenue and inventory', 'Cash and receivables', 'Price and volume'], 0, 'Gearing measures the extent of debt financing relative to equity.'), ('A major benefit of debt finance is:', ['Potential interest tax shield', 'No repayment obligation', 'No financial risk', 'Voting control for lenders in all cases'], 0, 'Tax-deductible interest can create value.'), ('A major cost of high gearing is:', ['Greater financial distress risk', 'Lower fixed commitments', 'Automatic dividend flexibility', 'No covenant exposure'], 0, 'Debt creates fixed servicing obligations and distress risk.'), ('Interest cover is typically calculated as:', ['Operating profit divided by interest', 'Interest divided by revenue', 'Debt divided by equity', 'Cash divided by tax'], 0, 'Interest cover indicates the ability of profit to service interest.')], 'Medium': [('If EBIT is 500 and interest is 100, interest cover is:', ['0.2 times', '4 times', '5 times', '6 times'], 2, '500/100 = 5 times.'), ('Which theory proposes an optimal capital structure balancing tax benefits and distress costs?', ['Trade-off theory', 'Pure expectations theory', 'Dividend irrelevance only', 'Purchasing power theory'], 0, 'Trade-off theory balances marginal benefits and costs of debt.'), ('The pecking-order theory predicts preference for:', ['Internal funds, then debt, then new equity', 'New equity first', 'Debt only', 'Dividends before investment'], 0, 'Information asymmetry supports that financing hierarchy.'), ('Operating gearing is high when a company has:', ['High fixed operating costs relative to variable costs', 'No fixed costs', 'Only equity finance', 'High current assets'], 0, 'Fixed operating costs make EBIT more sensitive to sales.')], 'Hard': [('EBIT is 1,000. Option A has no interest and 100 shares; Option B has interest 200 and 60 shares. Ignoring tax, EPS under B is:', ['8.00', '10.00', '13.33', '16.67'], 2, '(1,000 - 200)/60 = 13.33.'), ('Why might issuing equity reduce financial risk but dilute control?', ['It adds permanent funds without fixed interest but increases shares outstanding', 'It creates mandatory interest', 'It reduces the number of shareholders', 'It always raises gearing'], 0, 'Equity improves debt capacity but may dilute ownership and EPS.'), ('A company with volatile cash flows is considering substantial debt. What is the strongest concern?', ['Fixed debt service may be difficult in weak periods', 'Debt interest is discretionary', 'Volatility guarantees a tax shield', 'Gearing eliminates business risk'], 0, 'Cash-flow volatility reduces safe debt capacity.'), ('When comparing financing options, which combination is most complete?', ['Cost, risk, control, flexibility, covenant and cash-flow impacts', 'Coupon rate only', 'Accounting profit only', 'Issue speed only'], 0, 'Financing choices involve financial and strategic trade-offs.')]}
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
