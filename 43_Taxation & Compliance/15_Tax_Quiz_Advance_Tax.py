import streamlit as st
st.set_page_config(page_title='Chapter 15 Quiz - Advance Tax',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 15: Advance Tax')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes advance tax?', ['tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met'], 0, 'advance tax means tax paid during the income year before final assessment.'), ('What best describes instalment?', ['a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment'], 0, 'instalment means a scheduled portion of advance tax.'), ('What best describes estimated income?', ['the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax'], 0, 'estimated income means the forecast basis used where advance tax depends on expected liability.'), ('What best describes credit for advance tax?', ['amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability'], 0, 'credit for advance tax means amount available against final tax liability when statutory conditions are met.')], 'Medium': [('Which statement correctly applies advance tax in a tax computation or compliance context?', ['tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met'], 0, 'The correct application is: tax paid during the income year before final assessment.'), ('Which statement correctly applies instalment in a tax computation or compliance context?', ['a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment'], 0, 'The correct application is: a scheduled portion of advance tax.'), ('Which statement correctly applies estimated income in a tax computation or compliance context?', ['the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax'], 0, 'The correct application is: the forecast basis used where advance tax depends on expected liability.'), ('Which statement correctly applies credit for advance tax in a tax computation or compliance context?', ['amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability'], 0, 'The correct application is: amount available against final tax liability when statutory conditions are met.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of advance tax?', ['tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met'], 0, 'Apply the relevant law using this concept: tax paid during the income year before final assessment.'), ('In a practical tax scenario, which response shows the strongest understanding of instalment?', ['a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment'], 0, 'Apply the relevant law using this concept: a scheduled portion of advance tax.'), ('In a practical tax scenario, which response shows the strongest understanding of estimated income?', ['the forecast basis used where advance tax depends on expected liability', 'amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax'], 0, 'Apply the relevant law using this concept: the forecast basis used where advance tax depends on expected liability.'), ('In a practical tax scenario, which response shows the strongest understanding of credit for advance tax?', ['amount available against final tax liability when statutory conditions are met', 'tax paid during the income year before final assessment', 'a scheduled portion of advance tax', 'the forecast basis used where advance tax depends on expected liability'], 0, 'Apply the relevant law using this concept: amount available against final tax liability when statutory conditions are met.')]}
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
