import streamlit as st
st.set_page_config(page_title='Chapter 17 Quiz - Assessment',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 17: Assessment')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes self-assessment?', ['assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority'], 0, 'self-assessment means assessment based initially on the taxpayer return subject to legal checks.'), ('What best describes audit assessment?', ['examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks'], 0, 'audit assessment means examination of selected returns and supporting evidence.'), ('What best describes best-judgment assessment?', ['assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence'], 0, 'best-judgment assessment means assessment made from available information when statutory grounds exist.'), ('What best describes assessment order?', ['the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist'], 0, 'assessment order means the formal determination communicated by the tax authority.')], 'Medium': [('Which statement correctly applies self-assessment in a tax computation or compliance context?', ['assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority'], 0, 'The correct application is: assessment based initially on the taxpayer return subject to legal checks.'), ('Which statement correctly applies audit assessment in a tax computation or compliance context?', ['examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks'], 0, 'The correct application is: examination of selected returns and supporting evidence.'), ('Which statement correctly applies best-judgment assessment in a tax computation or compliance context?', ['assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence'], 0, 'The correct application is: assessment made from available information when statutory grounds exist.'), ('Which statement correctly applies assessment order in a tax computation or compliance context?', ['the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist'], 0, 'The correct application is: the formal determination communicated by the tax authority.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of self-assessment?', ['assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority'], 0, 'Apply the relevant law using this concept: assessment based initially on the taxpayer return subject to legal checks.'), ('In a practical tax scenario, which response shows the strongest understanding of audit assessment?', ['examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks'], 0, 'Apply the relevant law using this concept: examination of selected returns and supporting evidence.'), ('In a practical tax scenario, which response shows the strongest understanding of best-judgment assessment?', ['assessment made from available information when statutory grounds exist', 'the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence'], 0, 'Apply the relevant law using this concept: assessment made from available information when statutory grounds exist.'), ('In a practical tax scenario, which response shows the strongest understanding of assessment order?', ['the formal determination communicated by the tax authority', 'assessment based initially on the taxpayer return subject to legal checks', 'examination of selected returns and supporting evidence', 'assessment made from available information when statutory grounds exist'], 0, 'Apply the relevant law using this concept: the formal determination communicated by the tax authority.')]}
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
