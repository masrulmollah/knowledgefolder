import streamlit as st
st.set_page_config(page_title='Chapter 20 Quiz - Assessment of Companies',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 20: Assessment of Companies')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes company taxpayer?', ['a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable'], 0, 'company taxpayer means a corporate entity subject to company taxation rules.'), ('What best describes corporate tax rate?', ['the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules'], 0, 'corporate tax rate means the applicable rate determined by company type and relevant year.'), ('What best describes minimum tax for company?', ['a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year'], 0, 'minimum tax for company means a statutory minimum computation that may apply to a company.'), ('What best describes tax provision reconciliation?', ['comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company'], 0, 'tax provision reconciliation means comparison of accounting tax expense with current tax payable.')], 'Medium': [('Which statement correctly applies company taxpayer in a tax computation or compliance context?', ['a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable'], 0, 'The correct application is: a corporate entity subject to company taxation rules.'), ('Which statement correctly applies corporate tax rate in a tax computation or compliance context?', ['the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules'], 0, 'The correct application is: the applicable rate determined by company type and relevant year.'), ('Which statement correctly applies minimum tax for company in a tax computation or compliance context?', ['a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year'], 0, 'The correct application is: a statutory minimum computation that may apply to a company.'), ('Which statement correctly applies tax provision reconciliation in a tax computation or compliance context?', ['comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company'], 0, 'The correct application is: comparison of accounting tax expense with current tax payable.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of company taxpayer?', ['a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable'], 0, 'Apply the relevant law using this concept: a corporate entity subject to company taxation rules.'), ('In a practical tax scenario, which response shows the strongest understanding of corporate tax rate?', ['the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules'], 0, 'Apply the relevant law using this concept: the applicable rate determined by company type and relevant year.'), ('In a practical tax scenario, which response shows the strongest understanding of minimum tax for company?', ['a statutory minimum computation that may apply to a company', 'comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year'], 0, 'Apply the relevant law using this concept: a statutory minimum computation that may apply to a company.'), ('In a practical tax scenario, which response shows the strongest understanding of tax provision reconciliation?', ['comparison of accounting tax expense with current tax payable', 'a corporate entity subject to company taxation rules', 'the applicable rate determined by company type and relevant year', 'a statutory minimum computation that may apply to a company'], 0, 'Apply the relevant law using this concept: comparison of accounting tax expense with current tax payable.')]}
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
