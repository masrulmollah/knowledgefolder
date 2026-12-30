import streamlit as st
st.set_page_config(page_title='Chapter 3 Quiz - Charge of Income Tax',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 3: Charge of Income Tax')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes charge of income tax?', ['the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation'], 0, 'charge of income tax means the legal basis on which taxable income becomes subject to tax.'), ('What best describes total income?', ['income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax'], 0, 'total income means income computed under applicable heads after permitted adjustments.'), ('What best describes tax rate?', ['the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments'], 0, 'tax rate means the rate applied under the law for the relevant taxpayer and assessment year.'), ('What best describes minimum tax?', ['a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year'], 0, 'minimum tax means a statutory floor that may apply despite ordinary tax computation.')], 'Medium': [('Which statement correctly applies charge of income tax in a tax computation or compliance context?', ['the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation'], 0, 'The correct application is: the legal basis on which taxable income becomes subject to tax.'), ('Which statement correctly applies total income in a tax computation or compliance context?', ['income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax'], 0, 'The correct application is: income computed under applicable heads after permitted adjustments.'), ('Which statement correctly applies tax rate in a tax computation or compliance context?', ['the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments'], 0, 'The correct application is: the rate applied under the law for the relevant taxpayer and assessment year.'), ('Which statement correctly applies minimum tax in a tax computation or compliance context?', ['a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year'], 0, 'The correct application is: a statutory floor that may apply despite ordinary tax computation.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of charge of income tax?', ['the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation'], 0, 'Apply the relevant law using this concept: the legal basis on which taxable income becomes subject to tax.'), ('In a practical tax scenario, which response shows the strongest understanding of total income?', ['income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax'], 0, 'Apply the relevant law using this concept: income computed under applicable heads after permitted adjustments.'), ('In a practical tax scenario, which response shows the strongest understanding of tax rate?', ['the rate applied under the law for the relevant taxpayer and assessment year', 'a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments'], 0, 'Apply the relevant law using this concept: the rate applied under the law for the relevant taxpayer and assessment year.'), ('In a practical tax scenario, which response shows the strongest understanding of minimum tax?', ['a statutory floor that may apply despite ordinary tax computation', 'the legal basis on which taxable income becomes subject to tax', 'income computed under applicable heads after permitted adjustments', 'the rate applied under the law for the relevant taxpayer and assessment year'], 0, 'Apply the relevant law using this concept: a statutory floor that may apply despite ordinary tax computation.')]}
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
    if pct>=70: st.success("Well done. You reached the pass mark.")
    else: st.warning("Review the explanations and retry this level.")
    for i,(ans,q) in enumerate(zip(saved,questions),1):
        right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if ans==right else 'Review'}",expanded=ans!=right):
            st.write("Your answer:",ans or "Not answered");st.write("Correct answer:",right);st.info(q[3])
if st.button("Reset current level",use_container_width=True):
    for i in range(1,len(questions)+1): st.session_state.pop(f"{level}_q{i}",None)
    st.session_state.submitted=False;st.session_state.pop("saved_answers",None);st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Taxation & Compliance study material. Check the applicable assessment year, Finance Act, SROs and current law before professional use.")
