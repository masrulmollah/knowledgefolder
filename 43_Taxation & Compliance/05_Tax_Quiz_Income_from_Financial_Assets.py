import streamlit as st
st.set_page_config(page_title='Chapter 5 Quiz - Income from Financial Assets',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 5: Income from Financial Assets')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes interest income?', ['a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it'], 0, 'interest income means a return from deposits, loans, or debt-type financial assets.'), ('What best describes dividend income?', ['a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets'], 0, 'dividend income means a distribution arising from share ownership.'), ('What best describes financial asset?', ['an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership'], 0, 'financial asset means an asset giving rise to contractual or ownership-based financial returns.'), ('What best describes source deduction?', ['tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns'], 0, 'source deduction means tax withheld from specified financial payments where the law requires it.')], 'Medium': [('Which statement correctly applies interest income in a tax computation or compliance context?', ['a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it'], 0, 'The correct application is: a return from deposits, loans, or debt-type financial assets.'), ('Which statement correctly applies dividend income in a tax computation or compliance context?', ['a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets'], 0, 'The correct application is: a distribution arising from share ownership.'), ('Which statement correctly applies financial asset in a tax computation or compliance context?', ['an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership'], 0, 'The correct application is: an asset giving rise to contractual or ownership-based financial returns.'), ('Which statement correctly applies source deduction in a tax computation or compliance context?', ['tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns'], 0, 'The correct application is: tax withheld from specified financial payments where the law requires it.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of interest income?', ['a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it'], 0, 'Apply the relevant law using this concept: a return from deposits, loans, or debt-type financial assets.'), ('In a practical tax scenario, which response shows the strongest understanding of dividend income?', ['a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets'], 0, 'Apply the relevant law using this concept: a distribution arising from share ownership.'), ('In a practical tax scenario, which response shows the strongest understanding of financial asset?', ['an asset giving rise to contractual or ownership-based financial returns', 'tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership'], 0, 'Apply the relevant law using this concept: an asset giving rise to contractual or ownership-based financial returns.'), ('In a practical tax scenario, which response shows the strongest understanding of source deduction?', ['tax withheld from specified financial payments where the law requires it', 'a return from deposits, loans, or debt-type financial assets', 'a distribution arising from share ownership', 'an asset giving rise to contractual or ownership-based financial returns'], 0, 'Apply the relevant law using this concept: tax withheld from specified financial payments where the law requires it.')]}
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
