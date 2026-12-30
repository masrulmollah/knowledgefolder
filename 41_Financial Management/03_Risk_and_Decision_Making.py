import streamlit as st
st.set_page_config(page_title='Chapter 3 Quiz - Risk and Decision-Making',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 3: Risk and Decision-Making')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Expected value is calculated as:', ['Highest outcome only', 'Sum of each outcome multiplied by its probability', 'Average without probabilities', 'Worst outcome only'], 1, 'Expected value is the probability-weighted average outcome.'), ('Sensitivity analysis examines:', ['How project results change when one assumption changes', 'Only historical error', 'The exact probability distribution', 'Share ownership'], 0, 'Sensitivity analysis tests responsiveness to key variables.'), ('Data is biased when it is:', ['Not representative of the relevant population', 'Very large', 'Presented in a chart', 'Collected electronically'], 0, 'Bias occurs when data systematically fails to represent the population.'), ('Professional scepticism means:', ['Assuming all data is wrong', 'Questioning reliability, bias and conclusions', 'Ignoring quantitative evidence', 'Accepting model output automatically'], 1, 'Scepticism is a questioning, evidence-based attitude.')], 'Medium': [('A 40% chance of 100 and 60% chance of 20 gives an expected value of:', ['32', '52', '60', '80'], 1, '0.4 x 100 + 0.6 x 20 = 52.'), ('A decision tree is particularly useful for:', ['Sequential decisions with conditional outcomes', 'Calculating only WACC', 'Recording share issues', 'Preparing an income statement'], 0, 'Decision trees map decisions and uncertain events over stages.'), ("A project NPV becomes zero if sales volume falls by 8%. The 8% is the project's:", ['Margin of safety or sensitivity threshold', 'Expected value', 'Beta', 'Duration'], 0, 'It is the adverse change the project can withstand before NPV reaches zero.'), ('Which model type recommends an optimum action under constraints?', ['Descriptive', 'Diagnostic', 'Predictive', 'Prescriptive'], 3, 'Prescriptive analytics recommends actions, often using optimisation.')], 'Hard': [('A sample includes only customers who renewed. What risk arises when predicting renewal for all customers?', ['Survivorship or selection bias', 'Interest-rate risk', 'Translation exposure', 'No bias'], 0, 'Excluding non-renewers makes the sample unrepresentative.'), ('A project has expected NPV of 20 but a wide distribution including severe losses. What is the best conclusion?', ['Accept automatically', 'Consider expected value together with downside risk and risk appetite', 'Reject automatically', 'Ignore probability'], 1, 'An average alone can conceal material downside exposure.'), ('A model is accurate historically but market structure has changed. Why challenge its forecast?', ['Past relationships may no longer be stable', 'Historical fit guarantees future accuracy', 'More data removes all risk', 'Professional judgement is unnecessary'], 0, 'Structural change can make historical patterns unreliable.'), ('Two projects have equal expected NPV, but Project A has higher standard deviation. All else equal:', ['A has higher total variability', 'A is always preferable', 'A has lower risk', 'They must have identical outcomes'], 0, 'Standard deviation measures dispersion around the expected value.')]}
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
