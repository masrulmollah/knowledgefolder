import streamlit as st
st.set_page_config(page_title='Chapter 31 Quiz - Tax Planning',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 31: Tax Planning')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes tax planning?', ['lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction'], 0, 'tax planning means lawful arrangement of affairs while considering commercial purpose and risk.'), ('What best describes tax avoidance?', ['arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk'], 0, 'tax avoidance means arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules.'), ('What best describes tax evasion?', ['illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules'], 0, 'tax evasion means illegal concealment or misstatement to escape tax.'), ('What best describes commercial substance?', ['the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax'], 0, 'commercial substance means the real economic purpose and effect of a transaction.')], 'Medium': [('Which statement correctly applies tax planning in a tax computation or compliance context?', ['lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction'], 0, 'The correct application is: lawful arrangement of affairs while considering commercial purpose and risk.'), ('Which statement correctly applies tax avoidance in a tax computation or compliance context?', ['arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk'], 0, 'The correct application is: arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules.'), ('Which statement correctly applies tax evasion in a tax computation or compliance context?', ['illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules'], 0, 'The correct application is: illegal concealment or misstatement to escape tax.'), ('Which statement correctly applies commercial substance in a tax computation or compliance context?', ['the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax'], 0, 'The correct application is: the real economic purpose and effect of a transaction.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of tax planning?', ['lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction'], 0, 'Apply the relevant law using this concept: lawful arrangement of affairs while considering commercial purpose and risk.'), ('In a practical tax scenario, which response shows the strongest understanding of tax avoidance?', ['arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk'], 0, 'Apply the relevant law using this concept: arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules.'), ('In a practical tax scenario, which response shows the strongest understanding of tax evasion?', ['illegal concealment or misstatement to escape tax', 'the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules'], 0, 'Apply the relevant law using this concept: illegal concealment or misstatement to escape tax.'), ('In a practical tax scenario, which response shows the strongest understanding of commercial substance?', ['the real economic purpose and effect of a transaction', 'lawful arrangement of affairs while considering commercial purpose and risk', 'arrangements seeking tax advantages within legal form but potentially subject to anti-avoidance rules', 'illegal concealment or misstatement to escape tax'], 0, 'Apply the relevant law using this concept: the real economic purpose and effect of a transaction.')]}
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
