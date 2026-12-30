import streamlit as st
st.set_page_config(page_title='Chapter 12 Quiz - Set-off and Carry Forward of Losses',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 12: Set-off and Carry Forward of Losses')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes set-off of loss?', ['use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available'], 0, 'set-off of loss means use of an eligible loss against permitted income under statutory rules.'), ('What best describes carry forward?', ['preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules'], 0, 'carry forward means preservation of an eligible unrelieved loss for a later assessment year.'), ('What best describes loss restriction?', ['a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year'], 0, 'loss restriction means a rule limiting the income or period against which a loss may be used.'), ('What best describes continuity condition?', ['a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used'], 0, 'continuity condition means a statutory condition that may need to be met before relief is available.')], 'Medium': [('Which statement correctly applies set-off of loss in a tax computation or compliance context?', ['use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available'], 0, 'The correct application is: use of an eligible loss against permitted income under statutory rules.'), ('Which statement correctly applies carry forward in a tax computation or compliance context?', ['preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules'], 0, 'The correct application is: preservation of an eligible unrelieved loss for a later assessment year.'), ('Which statement correctly applies loss restriction in a tax computation or compliance context?', ['a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year'], 0, 'The correct application is: a rule limiting the income or period against which a loss may be used.'), ('Which statement correctly applies continuity condition in a tax computation or compliance context?', ['a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used'], 0, 'The correct application is: a statutory condition that may need to be met before relief is available.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of set-off of loss?', ['use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available'], 0, 'Apply the relevant law using this concept: use of an eligible loss against permitted income under statutory rules.'), ('In a practical tax scenario, which response shows the strongest understanding of carry forward?', ['preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules'], 0, 'Apply the relevant law using this concept: preservation of an eligible unrelieved loss for a later assessment year.'), ('In a practical tax scenario, which response shows the strongest understanding of loss restriction?', ['a rule limiting the income or period against which a loss may be used', 'a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year'], 0, 'Apply the relevant law using this concept: a rule limiting the income or period against which a loss may be used.'), ('In a practical tax scenario, which response shows the strongest understanding of continuity condition?', ['a statutory condition that may need to be met before relief is available', 'use of an eligible loss against permitted income under statutory rules', 'preservation of an eligible unrelieved loss for a later assessment year', 'a rule limiting the income or period against which a loss may be used'], 0, 'Apply the relevant law using this concept: a statutory condition that may need to be met before relief is available.')]}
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
