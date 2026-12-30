import streamlit as st
st.set_page_config(page_title='Chapter 1 Quiz - Sources and Structure of Bangladesh Income Tax Law',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 1: Sources and Structure of Bangladesh Income Tax Law')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes Income Tax Act 2023?', ['the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income'], 0, 'Income Tax Act 2023 means the principal statute governing income tax in Bangladesh.'), ('What best describes National Board of Revenue?', ['the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh'], 0, 'National Board of Revenue means the central tax administration authority.'), ('What best describes assessment year?', ['the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority'], 0, 'assessment year means the statutory period used for assessment of income.'), ('What best describes resident status?', ['a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income'], 0, 'resident status means a factor affecting the scope of taxable income.')], 'Medium': [('Which statement correctly applies Income Tax Act 2023 in a tax computation or compliance context?', ['the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income'], 0, 'The correct application is: the principal statute governing income tax in Bangladesh.'), ('Which statement correctly applies National Board of Revenue in a tax computation or compliance context?', ['the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh'], 0, 'The correct application is: the central tax administration authority.'), ('Which statement correctly applies assessment year in a tax computation or compliance context?', ['the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority'], 0, 'The correct application is: the statutory period used for assessment of income.'), ('Which statement correctly applies resident status in a tax computation or compliance context?', ['a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income'], 0, 'The correct application is: a factor affecting the scope of taxable income.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of Income Tax Act 2023?', ['the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income'], 0, 'Apply the relevant law using this concept: the principal statute governing income tax in Bangladesh.'), ('In a practical tax scenario, which response shows the strongest understanding of National Board of Revenue?', ['the central tax administration authority', 'the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh'], 0, 'Apply the relevant law using this concept: the central tax administration authority.'), ('In a practical tax scenario, which response shows the strongest understanding of assessment year?', ['the statutory period used for assessment of income', 'a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority'], 0, 'Apply the relevant law using this concept: the statutory period used for assessment of income.'), ('In a practical tax scenario, which response shows the strongest understanding of resident status?', ['a factor affecting the scope of taxable income', 'the principal statute governing income tax in Bangladesh', 'the central tax administration authority', 'the statutory period used for assessment of income'], 0, 'Apply the relevant law using this concept: a factor affecting the scope of taxable income.')]}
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
