import streamlit as st
st.set_page_config(page_title='Chapter 29 Quiz - Appeal Tribunal and Alternative Dispute Resolution',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 29: Appeal Tribunal and Alternative Dispute Resolution')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes appeal?', ['a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process'], 0, 'appeal means a statutory challenge to an assessment or specified order.'), ('What best describes appellate authority?', ['the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order'], 0, 'appellate authority means the forum empowered to hear a tax appeal.'), ('What best describes appeal deadline?', ['the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal'], 0, 'appeal deadline means the prescribed time for lodging the challenge.'), ('What best describes ADR settlement?', ['resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge'], 0, 'ADR settlement means resolution through an authorised alternative dispute process.')], 'Medium': [('Which statement correctly applies appeal in a tax computation or compliance context?', ['a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process'], 0, 'The correct application is: a statutory challenge to an assessment or specified order.'), ('Which statement correctly applies appellate authority in a tax computation or compliance context?', ['the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order'], 0, 'The correct application is: the forum empowered to hear a tax appeal.'), ('Which statement correctly applies appeal deadline in a tax computation or compliance context?', ['the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal'], 0, 'The correct application is: the prescribed time for lodging the challenge.'), ('Which statement correctly applies ADR settlement in a tax computation or compliance context?', ['resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge'], 0, 'The correct application is: resolution through an authorised alternative dispute process.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of appeal?', ['a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process'], 0, 'Apply the relevant law using this concept: a statutory challenge to an assessment or specified order.'), ('In a practical tax scenario, which response shows the strongest understanding of appellate authority?', ['the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order'], 0, 'Apply the relevant law using this concept: the forum empowered to hear a tax appeal.'), ('In a practical tax scenario, which response shows the strongest understanding of appeal deadline?', ['the prescribed time for lodging the challenge', 'resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal'], 0, 'Apply the relevant law using this concept: the prescribed time for lodging the challenge.'), ('In a practical tax scenario, which response shows the strongest understanding of ADR settlement?', ['resolution through an authorised alternative dispute process', 'a statutory challenge to an assessment or specified order', 'the forum empowered to hear a tax appeal', 'the prescribed time for lodging the challenge'], 0, 'Apply the relevant law using this concept: resolution through an authorised alternative dispute process.')]}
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
