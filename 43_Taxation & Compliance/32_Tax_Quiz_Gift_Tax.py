import streamlit as st
st.set_page_config(page_title='Chapter 32 Quiz - Gift Tax',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 32: Gift Tax')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes gift?', ['a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions'], 0, 'gift means a transfer without adequate consideration that falls within the statutory definition.'), ('What best describes donor?', ['the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition'], 0, 'donor means the person making the gift.'), ('What best describes donee?', ['the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift'], 0, 'donee means the person receiving the gift.'), ('What best describes exempt gift?', ['a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift'], 0, 'exempt gift means a qualifying transfer excluded under the Gift Tax law conditions.')], 'Medium': [('Which statement correctly applies gift in a tax computation or compliance context?', ['a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions'], 0, 'The correct application is: a transfer without adequate consideration that falls within the statutory definition.'), ('Which statement correctly applies donor in a tax computation or compliance context?', ['the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition'], 0, 'The correct application is: the person making the gift.'), ('Which statement correctly applies donee in a tax computation or compliance context?', ['the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift'], 0, 'The correct application is: the person receiving the gift.'), ('Which statement correctly applies exempt gift in a tax computation or compliance context?', ['a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift'], 0, 'The correct application is: a qualifying transfer excluded under the Gift Tax law conditions.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of gift?', ['a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions'], 0, 'Apply the relevant law using this concept: a transfer without adequate consideration that falls within the statutory definition.'), ('In a practical tax scenario, which response shows the strongest understanding of donor?', ['the person making the gift', 'the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition'], 0, 'Apply the relevant law using this concept: the person making the gift.'), ('In a practical tax scenario, which response shows the strongest understanding of donee?', ['the person receiving the gift', 'a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift'], 0, 'Apply the relevant law using this concept: the person receiving the gift.'), ('In a practical tax scenario, which response shows the strongest understanding of exempt gift?', ['a qualifying transfer excluded under the Gift Tax law conditions', 'a transfer without adequate consideration that falls within the statutory definition', 'the person making the gift', 'the person receiving the gift'], 0, 'Apply the relevant law using this concept: a qualifying transfer excluded under the Gift Tax law conditions.')]}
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
