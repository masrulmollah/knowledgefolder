import streamlit as st
st.set_page_config(page_title='Chapter 11 Quiz - Spreadsheet Formulae for Financial Management',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 11: Spreadsheet Formulae for Financial Management')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Which Excel function adds values in a range?', ['SUM', 'IRR', 'CORREL', 'STDEV'], 0, 'SUM adds values in specified cells.'), ("Which function estimates a project's internal rate of return?", ['PV', 'IRR', 'AVERAGE', 'POWER'], 1, 'IRR returns the rate that makes the cash-flow NPV zero.'), ('Which function calculates an arithmetic mean?', ['RATE', 'NPV', 'AVERAGE', 'CORREL'], 2, 'AVERAGE returns the arithmetic mean.'), ('Which function measures dispersion?', ['SUM', 'STDEV', 'PV', 'IRR'], 1, 'STDEV estimates standard deviation.')], 'Medium': [('If years 1-4 cash flows are in B2:E2 and discount rate in B1, project NPV excluding the time-zero amount in A2 is:', ['=NPV(B1,B2:E2)+A2', '=SUM(B2:E2)', '=IRR(A2:E2)', '=PV(B1,4,0)'], 0, 'Excel NPV discounts future-period flows, so the time-zero flow is added separately.'), ('Which Excel function can estimate a periodic rate from payment, periods and present value?', ['RATE', 'CORREL', 'STDEV', 'SUM'], 0, 'RATE solves for the periodic interest rate.'), ('CORREL close to -1 indicates:', ['Strong negative linear association', 'Strong positive association', 'No association', 'Equal averages'], 0, 'A coefficient near -1 shows a strong inverse linear relationship.'), ('POWER(1.08,3) returns:', ['1.08 x 3', '1.08 raised to the power 3', '3 divided by 1.08', '8% of 3'], 1, 'POWER evaluates exponentiation.')], 'Hard': [('Cash flows -100, 40, 50, 30 are in A1:D1. Which formula estimates IRR?', ['=IRR(A1:D1)', '=NPV(A1:D1)', '=RATE(A1:D1)', '=SUM(A1:D1)/4'], 0, 'IRR uses the complete periodic cash-flow series including the initial outflow.'), ('Why can Excel NPV be misstated if the initial investment is included in the NPV range?', ['Excel assumes all values in the range occur at period end, so time-zero cash flow is discounted incorrectly', 'Excel ignores negative values', 'Excel calculates IRR instead', 'Excel requires monthly data'], 0, 'Time-zero cash flow should normally be added outside the NPV function.'), ('A positive CORREL does not prove:', ['Causation', 'Association', 'Direction', 'A coefficient'], 0, 'Correlation measures linear association, not causal effect.'), ('When comparing volatility of series with very different means, which additional measure may help?', ['Coefficient of variation derived from STDEV divided by AVERAGE', 'SUM only', 'PV only', 'IRR only'], 0, 'Relative dispersion allows more meaningful comparison across scales.')]}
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
