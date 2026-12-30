import streamlit as st
st.set_page_config(page_title='Chapter 22 Quiz - Double Taxation Relief',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 22: Double Taxation Relief')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes foreign tax credit?', ['relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising'], 0, 'foreign tax credit means relief for qualifying foreign tax against domestic tax on the same income.'), ('What best describes double taxation agreement?', ['a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income'], 0, 'double taxation agreement means a treaty allocating taxing rights and providing relief mechanisms.'), ('What best describes residence state?', ['the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms'], 0, 'residence state means the jurisdiction treating the taxpayer as resident under applicable rules.'), ('What best describes source state?', ['the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules'], 0, 'source state means the jurisdiction where income arises or is treated as arising.')], 'Medium': [('Which statement correctly applies foreign tax credit in a tax computation or compliance context?', ['relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising'], 0, 'The correct application is: relief for qualifying foreign tax against domestic tax on the same income.'), ('Which statement correctly applies double taxation agreement in a tax computation or compliance context?', ['a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income'], 0, 'The correct application is: a treaty allocating taxing rights and providing relief mechanisms.'), ('Which statement correctly applies residence state in a tax computation or compliance context?', ['the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms'], 0, 'The correct application is: the jurisdiction treating the taxpayer as resident under applicable rules.'), ('Which statement correctly applies source state in a tax computation or compliance context?', ['the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules'], 0, 'The correct application is: the jurisdiction where income arises or is treated as arising.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of foreign tax credit?', ['relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising'], 0, 'Apply the relevant law using this concept: relief for qualifying foreign tax against domestic tax on the same income.'), ('In a practical tax scenario, which response shows the strongest understanding of double taxation agreement?', ['a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income'], 0, 'Apply the relevant law using this concept: a treaty allocating taxing rights and providing relief mechanisms.'), ('In a practical tax scenario, which response shows the strongest understanding of residence state?', ['the jurisdiction treating the taxpayer as resident under applicable rules', 'the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms'], 0, 'Apply the relevant law using this concept: the jurisdiction treating the taxpayer as resident under applicable rules.'), ('In a practical tax scenario, which response shows the strongest understanding of source state?', ['the jurisdiction where income arises or is treated as arising', 'relief for qualifying foreign tax against domestic tax on the same income', 'a treaty allocating taxing rights and providing relief mechanisms', 'the jurisdiction treating the taxpayer as resident under applicable rules'], 0, 'Apply the relevant law using this concept: the jurisdiction where income arises or is treated as arising.')]}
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
