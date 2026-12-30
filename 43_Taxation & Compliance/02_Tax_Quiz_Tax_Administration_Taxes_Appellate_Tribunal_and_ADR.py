import streamlit as st
st.set_page_config(page_title='Chapter 2 Quiz - Tax Administration Taxes Appellate Tribunal and ADR',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 2: Tax Administration Taxes Appellate Tribunal and ADR')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes tax administration?', ['the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act'], 0, 'tax administration means the institutional process for administering and enforcing tax law.'), ('What best describes Taxes Appellate Tribunal?', ['the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law'], 0, 'Taxes Appellate Tribunal means the specialist appellate forum for tax disputes.'), ('What best describes ADR?', ['a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes'], 0, 'ADR means a mechanism intended to resolve eligible disputes without completing ordinary litigation.'), ('What best describes jurisdiction?', ['the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation'], 0, 'jurisdiction means the legal authority of a tax officer or forum to act.')], 'Medium': [('Which statement correctly applies tax administration in a tax computation or compliance context?', ['the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act'], 0, 'The correct application is: the institutional process for administering and enforcing tax law.'), ('Which statement correctly applies Taxes Appellate Tribunal in a tax computation or compliance context?', ['the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law'], 0, 'The correct application is: the specialist appellate forum for tax disputes.'), ('Which statement correctly applies ADR in a tax computation or compliance context?', ['a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes'], 0, 'The correct application is: a mechanism intended to resolve eligible disputes without completing ordinary litigation.'), ('Which statement correctly applies jurisdiction in a tax computation or compliance context?', ['the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation'], 0, 'The correct application is: the legal authority of a tax officer or forum to act.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of tax administration?', ['the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act'], 0, 'Apply the relevant law using this concept: the institutional process for administering and enforcing tax law.'), ('In a practical tax scenario, which response shows the strongest understanding of Taxes Appellate Tribunal?', ['the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law'], 0, 'Apply the relevant law using this concept: the specialist appellate forum for tax disputes.'), ('In a practical tax scenario, which response shows the strongest understanding of ADR?', ['a mechanism intended to resolve eligible disputes without completing ordinary litigation', 'the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes'], 0, 'Apply the relevant law using this concept: a mechanism intended to resolve eligible disputes without completing ordinary litigation.'), ('In a practical tax scenario, which response shows the strongest understanding of jurisdiction?', ['the legal authority of a tax officer or forum to act', 'the institutional process for administering and enforcing tax law', 'the specialist appellate forum for tax disputes', 'a mechanism intended to resolve eligible disputes without completing ordinary litigation'], 0, 'Apply the relevant law using this concept: the legal authority of a tax officer or forum to act.')]}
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
