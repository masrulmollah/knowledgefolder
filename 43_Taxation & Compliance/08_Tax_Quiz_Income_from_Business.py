import streamlit as st
st.set_page_config(page_title='Chapter 8 Quiz - Income from Business',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 8: Income from Business')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes business income?', ['profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law'], 0, 'business income means profits and gains arising from carrying on a business or profession.'), ('What best describes allowable business expense?', ['an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession'], 0, 'allowable business expense means an expense deductible when it satisfies statutory business-purpose conditions.'), ('What best describes capital expenditure?', ['expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions'], 0, 'capital expenditure means expenditure generally not deducted as an ordinary revenue expense.'), ('What best describes inadmissible expense?', ['an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense'], 0, 'inadmissible expense means an expense disallowed by a specific or general restriction in tax law.')], 'Medium': [('Which statement correctly applies business income in a tax computation or compliance context?', ['profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law'], 0, 'The correct application is: profits and gains arising from carrying on a business or profession.'), ('Which statement correctly applies allowable business expense in a tax computation or compliance context?', ['an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession'], 0, 'The correct application is: an expense deductible when it satisfies statutory business-purpose conditions.'), ('Which statement correctly applies capital expenditure in a tax computation or compliance context?', ['expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions'], 0, 'The correct application is: expenditure generally not deducted as an ordinary revenue expense.'), ('Which statement correctly applies inadmissible expense in a tax computation or compliance context?', ['an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense'], 0, 'The correct application is: an expense disallowed by a specific or general restriction in tax law.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of business income?', ['profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law'], 0, 'Apply the relevant law using this concept: profits and gains arising from carrying on a business or profession.'), ('In a practical tax scenario, which response shows the strongest understanding of allowable business expense?', ['an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession'], 0, 'Apply the relevant law using this concept: an expense deductible when it satisfies statutory business-purpose conditions.'), ('In a practical tax scenario, which response shows the strongest understanding of capital expenditure?', ['expenditure generally not deducted as an ordinary revenue expense', 'an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions'], 0, 'Apply the relevant law using this concept: expenditure generally not deducted as an ordinary revenue expense.'), ('In a practical tax scenario, which response shows the strongest understanding of inadmissible expense?', ['an expense disallowed by a specific or general restriction in tax law', 'profits and gains arising from carrying on a business or profession', 'an expense deductible when it satisfies statutory business-purpose conditions', 'expenditure generally not deducted as an ordinary revenue expense'], 0, 'Apply the relevant law using this concept: an expense disallowed by a specific or general restriction in tax law.')]}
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
