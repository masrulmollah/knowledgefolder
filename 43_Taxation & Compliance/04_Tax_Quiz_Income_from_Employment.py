import streamlit as st
st.set_page_config(page_title='Chapter 4 Quiz - Income from Employment',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 4: Income from Employment')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes salary and wages?', ['employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules'], 0, 'salary and wages means employment-related remuneration included under the employment head.'), ('What best describes perquisite?', ['a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head'], 0, 'perquisite means a non-cash or additional benefit arising from employment.'), ('What best describes allowance?', ['an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment'], 0, 'allowance means an employment payment whose treatment depends on the applicable law.'), ('What best describes employer contribution?', ['a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law'], 0, 'employer contribution means a contribution whose tax treatment depends on the relevant fund and rules.')], 'Medium': [('Which statement correctly applies salary and wages in a tax computation or compliance context?', ['employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules'], 0, 'The correct application is: employment-related remuneration included under the employment head.'), ('Which statement correctly applies perquisite in a tax computation or compliance context?', ['a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head'], 0, 'The correct application is: a non-cash or additional benefit arising from employment.'), ('Which statement correctly applies allowance in a tax computation or compliance context?', ['an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment'], 0, 'The correct application is: an employment payment whose treatment depends on the applicable law.'), ('Which statement correctly applies employer contribution in a tax computation or compliance context?', ['a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law'], 0, 'The correct application is: a contribution whose tax treatment depends on the relevant fund and rules.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of salary and wages?', ['employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules'], 0, 'Apply the relevant law using this concept: employment-related remuneration included under the employment head.'), ('In a practical tax scenario, which response shows the strongest understanding of perquisite?', ['a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head'], 0, 'Apply the relevant law using this concept: a non-cash or additional benefit arising from employment.'), ('In a practical tax scenario, which response shows the strongest understanding of allowance?', ['an employment payment whose treatment depends on the applicable law', 'a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment'], 0, 'Apply the relevant law using this concept: an employment payment whose treatment depends on the applicable law.'), ('In a practical tax scenario, which response shows the strongest understanding of employer contribution?', ['a contribution whose tax treatment depends on the relevant fund and rules', 'employment-related remuneration included under the employment head', 'a non-cash or additional benefit arising from employment', 'an employment payment whose treatment depends on the applicable law'], 0, 'Apply the relevant law using this concept: a contribution whose tax treatment depends on the relevant fund and rules.')]}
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
