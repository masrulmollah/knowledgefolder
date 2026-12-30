import streamlit as st
st.set_page_config(page_title='Chapter 30 Quiz - Ethics in Taxation',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 30: Ethics in Taxation')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes integrity?', ['being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession'], 0, 'integrity means being honest and straightforward in tax work.'), ('What best describes objectivity?', ['avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work'], 0, 'objectivity means avoiding bias and conflicts that impair professional judgement.'), ('What best describes confidentiality?', ['protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement'], 0, 'confidentiality means protecting taxpayer information except where disclosure is authorised or required.'), ('What best describes professional behaviour?', ['complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required'], 0, 'professional behaviour means complying with law and avoiding conduct discrediting the profession.')], 'Medium': [('Which statement correctly applies integrity in a tax computation or compliance context?', ['being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession'], 0, 'The correct application is: being honest and straightforward in tax work.'), ('Which statement correctly applies objectivity in a tax computation or compliance context?', ['avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work'], 0, 'The correct application is: avoiding bias and conflicts that impair professional judgement.'), ('Which statement correctly applies confidentiality in a tax computation or compliance context?', ['protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement'], 0, 'The correct application is: protecting taxpayer information except where disclosure is authorised or required.'), ('Which statement correctly applies professional behaviour in a tax computation or compliance context?', ['complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required'], 0, 'The correct application is: complying with law and avoiding conduct discrediting the profession.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of integrity?', ['being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession'], 0, 'Apply the relevant law using this concept: being honest and straightforward in tax work.'), ('In a practical tax scenario, which response shows the strongest understanding of objectivity?', ['avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work'], 0, 'Apply the relevant law using this concept: avoiding bias and conflicts that impair professional judgement.'), ('In a practical tax scenario, which response shows the strongest understanding of confidentiality?', ['protecting taxpayer information except where disclosure is authorised or required', 'complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement'], 0, 'Apply the relevant law using this concept: protecting taxpayer information except where disclosure is authorised or required.'), ('In a practical tax scenario, which response shows the strongest understanding of professional behaviour?', ['complying with law and avoiding conduct discrediting the profession', 'being honest and straightforward in tax work', 'avoiding bias and conflicts that impair professional judgement', 'protecting taxpayer information except where disclosure is authorised or required'], 0, 'Apply the relevant law using this concept: complying with law and avoiding conduct discrediting the profession.')]}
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
