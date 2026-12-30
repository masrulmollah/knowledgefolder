import streamlit as st
st.set_page_config(page_title='Chapter 14 Quiz - Tax Deducted at Source',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 14: Tax Deducted at Source')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes withholding agent?', ['the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences'], 0, 'withholding agent means the person responsible for deducting tax from a specified payment.'), ('What best describes deduction at source?', ['collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment'], 0, 'deduction at source means collection of tax when a prescribed payment is made or credited.'), ('What best describes withholding certificate?', ['evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited'], 0, 'withholding certificate means evidence of tax deducted and deposited.'), ('What best describes failure to deduct?', ['a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited'], 0, 'failure to deduct means a compliance failure that may trigger tax, interest, or penalty consequences.')], 'Medium': [('Which statement correctly applies withholding agent in a tax computation or compliance context?', ['the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences'], 0, 'The correct application is: the person responsible for deducting tax from a specified payment.'), ('Which statement correctly applies deduction at source in a tax computation or compliance context?', ['collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment'], 0, 'The correct application is: collection of tax when a prescribed payment is made or credited.'), ('Which statement correctly applies withholding certificate in a tax computation or compliance context?', ['evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited'], 0, 'The correct application is: evidence of tax deducted and deposited.'), ('Which statement correctly applies failure to deduct in a tax computation or compliance context?', ['a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited'], 0, 'The correct application is: a compliance failure that may trigger tax, interest, or penalty consequences.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of withholding agent?', ['the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences'], 0, 'Apply the relevant law using this concept: the person responsible for deducting tax from a specified payment.'), ('In a practical tax scenario, which response shows the strongest understanding of deduction at source?', ['collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment'], 0, 'Apply the relevant law using this concept: collection of tax when a prescribed payment is made or credited.'), ('In a practical tax scenario, which response shows the strongest understanding of withholding certificate?', ['evidence of tax deducted and deposited', 'a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited'], 0, 'Apply the relevant law using this concept: evidence of tax deducted and deposited.'), ('In a practical tax scenario, which response shows the strongest understanding of failure to deduct?', ['a compliance failure that may trigger tax, interest, or penalty consequences', 'the person responsible for deducting tax from a specified payment', 'collection of tax when a prescribed payment is made or credited', 'evidence of tax deducted and deposited'], 0, 'Apply the relevant law using this concept: a compliance failure that may trigger tax, interest, or penalty consequences.')]}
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
