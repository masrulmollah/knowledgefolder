import streamlit as st
st.set_page_config(page_title='Chapter 26 Quiz - International Tax and Double Taxation',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 26: International Tax and Double Taxation')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes permanent establishment?', ['a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates'], 0, 'permanent establishment means a taxable business presence determined under domestic law or treaty.'), ('What best describes withholding on cross-border payment?', ['source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty'], 0, 'withholding on cross-border payment means source collection applied to specified non-resident payments.'), ('What best describes treaty relief?', ['relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments'], 0, 'treaty relief means relief available when eligibility and procedural conditions are met.'), ('What best describes beneficial ownership?', ['a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met'], 0, 'beneficial ownership means a treaty concept relevant to entitlement for certain reduced rates.')], 'Medium': [('Which statement correctly applies permanent establishment in a tax computation or compliance context?', ['a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates'], 0, 'The correct application is: a taxable business presence determined under domestic law or treaty.'), ('Which statement correctly applies withholding on cross-border payment in a tax computation or compliance context?', ['source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty'], 0, 'The correct application is: source collection applied to specified non-resident payments.'), ('Which statement correctly applies treaty relief in a tax computation or compliance context?', ['relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments'], 0, 'The correct application is: relief available when eligibility and procedural conditions are met.'), ('Which statement correctly applies beneficial ownership in a tax computation or compliance context?', ['a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met'], 0, 'The correct application is: a treaty concept relevant to entitlement for certain reduced rates.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of permanent establishment?', ['a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates'], 0, 'Apply the relevant law using this concept: a taxable business presence determined under domestic law or treaty.'), ('In a practical tax scenario, which response shows the strongest understanding of withholding on cross-border payment?', ['source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty'], 0, 'Apply the relevant law using this concept: source collection applied to specified non-resident payments.'), ('In a practical tax scenario, which response shows the strongest understanding of treaty relief?', ['relief available when eligibility and procedural conditions are met', 'a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments'], 0, 'Apply the relevant law using this concept: relief available when eligibility and procedural conditions are met.'), ('In a practical tax scenario, which response shows the strongest understanding of beneficial ownership?', ['a treaty concept relevant to entitlement for certain reduced rates', 'a taxable business presence determined under domestic law or treaty', 'source collection applied to specified non-resident payments', 'relief available when eligibility and procedural conditions are met'], 0, 'Apply the relevant law using this concept: a treaty concept relevant to entitlement for certain reduced rates.')]}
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
