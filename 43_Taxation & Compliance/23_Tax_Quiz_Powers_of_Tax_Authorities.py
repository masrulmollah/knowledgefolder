import streamlit as st
st.set_page_config(page_title='Chapter 23 Quiz - Powers of Tax Authorities',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 23: Powers of Tax Authorities')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes information request?', ['a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence'], 0, 'information request means a statutory power to require relevant information or documents.'), ('What best describes inspection?', ['examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents'], 0, 'inspection means examination of records or premises under lawful authority.'), ('What best describes search and seizure?', ['an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority'], 0, 'search and seizure means an intrusive power usable only under statutory conditions.'), ('What best describes summons?', ['a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions'], 0, 'summons means a formal requirement to attend or produce evidence.')], 'Medium': [('Which statement correctly applies information request in a tax computation or compliance context?', ['a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence'], 0, 'The correct application is: a statutory power to require relevant information or documents.'), ('Which statement correctly applies inspection in a tax computation or compliance context?', ['examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents'], 0, 'The correct application is: examination of records or premises under lawful authority.'), ('Which statement correctly applies search and seizure in a tax computation or compliance context?', ['an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority'], 0, 'The correct application is: an intrusive power usable only under statutory conditions.'), ('Which statement correctly applies summons in a tax computation or compliance context?', ['a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions'], 0, 'The correct application is: a formal requirement to attend or produce evidence.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of information request?', ['a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence'], 0, 'Apply the relevant law using this concept: a statutory power to require relevant information or documents.'), ('In a practical tax scenario, which response shows the strongest understanding of inspection?', ['examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents'], 0, 'Apply the relevant law using this concept: examination of records or premises under lawful authority.'), ('In a practical tax scenario, which response shows the strongest understanding of search and seizure?', ['an intrusive power usable only under statutory conditions', 'a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority'], 0, 'Apply the relevant law using this concept: an intrusive power usable only under statutory conditions.'), ('In a practical tax scenario, which response shows the strongest understanding of summons?', ['a formal requirement to attend or produce evidence', 'a statutory power to require relevant information or documents', 'examination of records or premises under lawful authority', 'an intrusive power usable only under statutory conditions'], 0, 'Apply the relevant law using this concept: a formal requirement to attend or produce evidence.')]}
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
