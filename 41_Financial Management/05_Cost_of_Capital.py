import streamlit as st
st.set_page_config(page_title='Chapter 5 Quiz - Cost of Capital',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 5: Cost of Capital')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Cost of capital represents:', ['Required return demanded by providers of finance', 'Historic accounting profit', 'Corporate tax only', 'Nominal share value'], 0, 'It is the opportunity cost or required return of capital providers.'), ('Under CAPM, cost of equity equals:', ['Risk-free rate + beta x market risk premium', 'Dividend + tax rate', 'Debt rate x beta', 'Profit / assets'], 0, 'CAPM links systematic risk to required equity return.'), ('The after-tax cost of debt is lower because:', ['Interest may provide a tax shield', 'Debt has no risk', 'Dividends are tax deductible', 'Principal is free'], 0, 'Tax relief on interest reduces the effective company cost.'), ('WACC weights component costs by:', ['Market values of financing sources', 'Number of investors', 'Historic issue price only', 'Accounting revenue'], 0, 'Market-value weights reflect current opportunity costs.')], 'Medium': [('If risk-free rate is 5%, beta 1.2 and market risk premium 6%, CAPM cost of equity is:', ['7.2%', '11.0%', '12.2%', '13.2%'], 2, '5% + 1.2 x 6% = 12.2%.'), ('Debt costs 10% before tax and tax is 30%. After-tax cost is:', ['3%', '7%', '10%', '13%'], 1, '10% x (1 - 0.30) = 7%.'), ('A company has 60% equity costing 14% and 40% debt costing 6% after tax. WACC is:', ['8.0%', '10.8%', '11.6%', '20.0%'], 1, '0.6 x 14% + 0.4 x 6% = 10.8%.'), ('Why is a project-specific discount rate sometimes needed?', ["The project's risk differs materially from existing operations", 'WACC is never useful', 'All projects have identical risk', 'Tax is irrelevant'], 0, 'The discount rate should match project business and financing risk.')], 'Hard': [('A comparable company has equity beta 1.4, debt 40 and equity 60, tax 25%. Its asset beta assuming debt beta zero is closest to:', ['0.70', '0.93', '1.17', '1.40'], 1, 'Asset beta = 1.4 x 60/(60 + 40 x 0.75) = 0.933.'), ('Why use market rather than book weights in WACC?', ['Market values reflect current investor-required returns and opportunity costs', 'Book values are always higher', 'Market values remove risk', 'Accounting standards require it for every purpose'], 0, 'WACC is a current marginal-return concept.'), ('A project has higher operating risk than the company. Using company WACC unchanged would most likely:', ['Overvalue the project', 'Undervalue the project', 'Have no effect', 'Make NPV zero'], 0, 'Too low a discount rate inflates present value.'), ("Redeemable debt's cost is best estimated using:", ['The yield equating market price with after-tax interest and redemption cash flows', 'Coupon rate only', 'Nominal value only', 'Dividend yield'], 0, "The relevant cost is the debt's current yield to maturity adjusted for tax.")]}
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
