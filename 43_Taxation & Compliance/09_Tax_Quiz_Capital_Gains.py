import streamlit as st
st.set_page_config(page_title='Chapter 9 Quiz - Capital Gains',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 9: Capital Gains')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes capital asset?', ['an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules'], 0, 'capital asset means an asset whose disposal may create a taxable capital gain.'), ('What best describes disposal consideration?', ['the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain'], 0, 'disposal consideration means the amount or value attributed to transfer of the asset.'), ('What best describes cost base?', ['eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset'], 0, 'cost base means eligible acquisition and related costs considered in computing gain.'), ('What best describes capital loss?', ['a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain'], 0, 'capital loss means a loss whose relief is governed by specific statutory rules.')], 'Medium': [('Which statement correctly applies capital asset in a tax computation or compliance context?', ['an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules'], 0, 'The correct application is: an asset whose disposal may create a taxable capital gain.'), ('Which statement correctly applies disposal consideration in a tax computation or compliance context?', ['the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain'], 0, 'The correct application is: the amount or value attributed to transfer of the asset.'), ('Which statement correctly applies cost base in a tax computation or compliance context?', ['eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset'], 0, 'The correct application is: eligible acquisition and related costs considered in computing gain.'), ('Which statement correctly applies capital loss in a tax computation or compliance context?', ['a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain'], 0, 'The correct application is: a loss whose relief is governed by specific statutory rules.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of capital asset?', ['an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules'], 0, 'Apply the relevant law using this concept: an asset whose disposal may create a taxable capital gain.'), ('In a practical tax scenario, which response shows the strongest understanding of disposal consideration?', ['the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain'], 0, 'Apply the relevant law using this concept: the amount or value attributed to transfer of the asset.'), ('In a practical tax scenario, which response shows the strongest understanding of cost base?', ['eligible acquisition and related costs considered in computing gain', 'a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset'], 0, 'Apply the relevant law using this concept: eligible acquisition and related costs considered in computing gain.'), ('In a practical tax scenario, which response shows the strongest understanding of capital loss?', ['a loss whose relief is governed by specific statutory rules', 'an asset whose disposal may create a taxable capital gain', 'the amount or value attributed to transfer of the asset', 'eligible acquisition and related costs considered in computing gain'], 0, 'Apply the relevant law using this concept: a loss whose relief is governed by specific statutory rules.')]}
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
