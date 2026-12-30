import streamlit as st
st.set_page_config(page_title='Chapter 13 Quiz - Exemptions and Tax Holiday',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 13: Exemptions and Tax Holiday')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes exempt income?', ['income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption'], 0, 'exempt income means income excluded from tax where statutory conditions are satisfied.'), ('What best describes tax holiday?', ['time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied'], 0, 'tax holiday means time-limited relief available to qualifying activities or entities.'), ('What best describes approval condition?', ['a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities'], 0, 'approval condition means a requirement that must be met to obtain or retain a relief.'), ('What best describes compliance condition?', ['filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief'], 0, 'compliance condition means filing, record, or operational requirements attached to an exemption.')], 'Medium': [('Which statement correctly applies exempt income in a tax computation or compliance context?', ['income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption'], 0, 'The correct application is: income excluded from tax where statutory conditions are satisfied.'), ('Which statement correctly applies tax holiday in a tax computation or compliance context?', ['time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied'], 0, 'The correct application is: time-limited relief available to qualifying activities or entities.'), ('Which statement correctly applies approval condition in a tax computation or compliance context?', ['a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities'], 0, 'The correct application is: a requirement that must be met to obtain or retain a relief.'), ('Which statement correctly applies compliance condition in a tax computation or compliance context?', ['filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief'], 0, 'The correct application is: filing, record, or operational requirements attached to an exemption.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of exempt income?', ['income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption'], 0, 'Apply the relevant law using this concept: income excluded from tax where statutory conditions are satisfied.'), ('In a practical tax scenario, which response shows the strongest understanding of tax holiday?', ['time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied'], 0, 'Apply the relevant law using this concept: time-limited relief available to qualifying activities or entities.'), ('In a practical tax scenario, which response shows the strongest understanding of approval condition?', ['a requirement that must be met to obtain or retain a relief', 'filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities'], 0, 'Apply the relevant law using this concept: a requirement that must be met to obtain or retain a relief.'), ('In a practical tax scenario, which response shows the strongest understanding of compliance condition?', ['filing, record, or operational requirements attached to an exemption', 'income excluded from tax where statutory conditions are satisfied', 'time-limited relief available to qualifying activities or entities', 'a requirement that must be met to obtain or retain a relief'], 0, 'Apply the relevant law using this concept: filing, record, or operational requirements attached to an exemption.')]}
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
