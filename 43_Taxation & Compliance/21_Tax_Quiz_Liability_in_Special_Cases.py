import streamlit as st
st.set_page_config(page_title='Chapter 21 Quiz - Liability in Special Cases',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 21: Liability in Special Cases')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes representative assessee?', ['a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up'], 0, 'representative assessee means a person legally responsible for another taxpayer in specified circumstances.'), ('What best describes successor liability?', ['tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances'], 0, 'successor liability means tax responsibility arising on succession to a business or position.'), ('What best describes estate liability?', ['tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position'], 0, 'estate liability means tax responsibility associated with a deceased person estate.'), ('What best describes liquidation liability?', ['tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate'], 0, 'liquidation liability means tax obligations requiring attention when an entity is wound up.')], 'Medium': [('Which statement correctly applies representative assessee in a tax computation or compliance context?', ['a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up'], 0, 'The correct application is: a person legally responsible for another taxpayer in specified circumstances.'), ('Which statement correctly applies successor liability in a tax computation or compliance context?', ['tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances'], 0, 'The correct application is: tax responsibility arising on succession to a business or position.'), ('Which statement correctly applies estate liability in a tax computation or compliance context?', ['tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position'], 0, 'The correct application is: tax responsibility associated with a deceased person estate.'), ('Which statement correctly applies liquidation liability in a tax computation or compliance context?', ['tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate'], 0, 'The correct application is: tax obligations requiring attention when an entity is wound up.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of representative assessee?', ['a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up'], 0, 'Apply the relevant law using this concept: a person legally responsible for another taxpayer in specified circumstances.'), ('In a practical tax scenario, which response shows the strongest understanding of successor liability?', ['tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances'], 0, 'Apply the relevant law using this concept: tax responsibility arising on succession to a business or position.'), ('In a practical tax scenario, which response shows the strongest understanding of estate liability?', ['tax responsibility associated with a deceased person estate', 'tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position'], 0, 'Apply the relevant law using this concept: tax responsibility associated with a deceased person estate.'), ('In a practical tax scenario, which response shows the strongest understanding of liquidation liability?', ['tax obligations requiring attention when an entity is wound up', 'a person legally responsible for another taxpayer in specified circumstances', 'tax responsibility arising on succession to a business or position', 'tax responsibility associated with a deceased person estate'], 0, 'Apply the relevant law using this concept: tax obligations requiring attention when an entity is wound up.')]}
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
