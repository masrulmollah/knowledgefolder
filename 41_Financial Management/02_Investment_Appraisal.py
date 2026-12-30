import streamlit as st
st.set_page_config(page_title='Chapter 2 Quiz - Investment Appraisal',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 2: Investment Appraisal')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('A project costs 100 and returns 60 in year 1 and 60 in year 2. Its undiscounted payback is:', ['1.00 years', '1.67 years', '2.00 years', '2.40 years'], 1, 'After year 1, 40 remains; 40/60 of year 2 gives 1.67 years.'), ('A positive NPV indicates that a project is expected to:', ['Earn below the discount rate', 'Add value at the chosen discount rate', 'Have no risk', 'Recover cash immediately'], 1, 'Positive NPV means discounted inflows exceed discounted outflows.'), ('IRR is the discount rate at which:', ['Payback is one year', 'NPV equals zero', 'Accounting profit is maximised', 'Cash inflows equal revenue'], 1, 'IRR is the rate that sets NPV to zero.'), ('Which cash flow is normally relevant to project appraisal?', ['A sunk feasibility cost already paid', 'An incremental future cash flow caused by the project', 'Allocated head-office cost unchanged by the project', 'Historic depreciation'], 1, 'Relevant cash flows are future, incremental and attributable to the decision.')], 'Medium': [('A project receives 121 in two years. At 10%, its present value is:', ['100', '110', '121', '146.41'], 0, '121/(1.10)^2 = 100.'), ('Working capital invested at project start and fully recovered at the end should be:', ['Ignored throughout', 'An initial outflow and terminal inflow', 'An annual depreciation charge', 'Only a terminal outflow'], 1, 'Working capital is tied up initially and released on completion.'), ('Why is NPV generally preferred to payback?', ['NPV ignores timing', 'NPV considers all relevant cash flows and time value', 'NPV never needs estimates', 'NPV uses accounting profit'], 1, 'NPV discounts all relevant project cash flows.'), ('Under single-period capital rationing with divisible projects, selection commonly uses:', ['Profitability index', 'Payback only', 'ARR only', 'Nominal share value'], 0, 'Value per unit of constrained capital helps rank divisible projects.')], 'Hard': [('Two mutually exclusive projects have conflicting NPV and IRR rankings. Which criterion should normally dominate?', ['IRR', 'NPV', 'Payback', 'Accounting profit'], 1, 'NPV measures absolute value added and is preferred for mutually exclusive choices.'), ('A machine costs 500, has annual cash inflows of 180 for four years, and no residual value. At 10%, the annuity factor is 3.170. NPV is:', ['70.6', '-70.6', '220.0', '570.6'], 0, '180 x 3.170 - 500 = 70.6.'), ('A replacement lowers annual cash operating costs but increases depreciation. Which item drives the appraisal?', ['Incremental cash cost savings', 'Incremental depreciation alone', 'Historic book value', 'Allocated fixed cost unchanged'], 0, 'Investment appraisal uses incremental cash flows, not non-cash depreciation itself.'), ('A project with conventional cash flows has IRR of 14% and cost of capital of 12%. The decision is:', ['Reject because IRR exceeds cost', 'Accept, subject to qualitative and risk considerations', 'Reject because NPV must be negative', 'Indifferent'], 1, 'IRR above the required return implies positive NPV for conventional cash flows.')]}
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
