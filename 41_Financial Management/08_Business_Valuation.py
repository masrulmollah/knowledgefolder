import streamlit as st
st.set_page_config(page_title='Chapter 8 Quiz - Business Valuation',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 8: Business Valuation')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('A dividend valuation model values equity using:', ['Present value of expected future dividends', 'Historic asset cost only', 'Revenue only', 'Debt coupons'], 0, 'Equity value is the discounted value of expected shareholder cash flows.'), ('An earnings multiple valuation commonly applies:', ['A P/E multiple to maintainable earnings', 'A debt ratio to revenue', 'A tax rate to assets', 'A coupon to inventory'], 0, 'Comparable P/E multiples can estimate equity value.'), ('Net asset valuation focuses on:', ['Value of assets less liabilities', 'Future dividends only', 'Sales volume only', 'Interest cover'], 0, 'It derives equity value from adjusted net assets.'), ('Enterprise value represents value attributable to:', ['Debt and equity providers together', 'Ordinary shareholders only', 'Employees only', 'Tax authority'], 0, 'Enterprise value is the value of operations before net debt is deducted.')], 'Medium': [('Expected next dividend is 6, growth is 4%, and cost of equity is 10%. Gordon value is:', ['60', '100', '104', '150'], 1, '6/(0.10 - 0.04) = 100.'), ('Maintainable earnings are 20 and comparable P/E is 8. Equity value is:', ['2.5', '28', '160', '200'], 2, '20 x 8 = 160.'), ('Enterprise value is 500 and net debt is 120. Equity value is:', ['380', '500', '620', '4.17'], 0, 'Equity value = enterprise value - net debt = 380.'), ('Why adjust reported profit before applying a P/E multiple?', ['To estimate maintainable earnings by removing exceptional or non-recurring items', 'To maximise tax', 'To remove all expenses', 'To calculate debt beta'], 0, 'Valuation should use sustainable earnings.')], 'Hard': [('A company has FCFF next year of 30, perpetual growth 3% and WACC 9%. Enterprise value is:', ['333.3', '500', '515', '1,000'], 1, '30/(0.09 - 0.03) = 500.'), ('A minority shareholding may be valued below a pro-rata controlling value because of:', ['Lack of control and marketability', 'Higher voting power', 'Guaranteed dividends', 'Lower risk always'], 0, 'Minority and illiquidity discounts may be relevant.'), ('Why can a single comparable-company multiple mislead?', ['Differences in growth, risk, accounting policy and capital structure may impair comparability', 'Multiples always equal DCF', 'Market prices are never useful', 'Earnings are always cash'], 0, 'Comparable valuation needs careful normalisation and selection.'), ('A target has strong assets but weak current earnings due to temporary restructuring. Which approach adds useful perspective?', ['Adjusted net asset value alongside income-based methods', 'Current P/E only', 'Dividend yield only', 'Historic nominal value'], 0, 'Triangulating asset and earnings/cash-flow approaches can address unusual current performance.')]}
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
