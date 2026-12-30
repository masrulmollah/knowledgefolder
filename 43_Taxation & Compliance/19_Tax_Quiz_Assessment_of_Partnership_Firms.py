import streamlit as st
st.set_page_config(page_title='Chapter 19 Quiz - Assessment of Partnership Firms',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 19: Assessment of Partnership Firms')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes partnership firm?', ['a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules'], 0, 'partnership firm means a firm assessed under rules applicable to partnership income.'), ('What best describes partner share?', ['the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income'], 0, 'partner share means the partner allocation determined after computing firm income.'), ('What best describes firm-level compliance?', ['return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income'], 0, 'firm-level compliance means return and documentation obligations of the partnership.'), ('What best describes partner remuneration?', ['a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership'], 0, 'partner remuneration means a payment whose deductibility and taxation depend on statutory rules.')], 'Medium': [('Which statement correctly applies partnership firm in a tax computation or compliance context?', ['a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules'], 0, 'The correct application is: a firm assessed under rules applicable to partnership income.'), ('Which statement correctly applies partner share in a tax computation or compliance context?', ['the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income'], 0, 'The correct application is: the partner allocation determined after computing firm income.'), ('Which statement correctly applies firm-level compliance in a tax computation or compliance context?', ['return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income'], 0, 'The correct application is: return and documentation obligations of the partnership.'), ('Which statement correctly applies partner remuneration in a tax computation or compliance context?', ['a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership'], 0, 'The correct application is: a payment whose deductibility and taxation depend on statutory rules.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of partnership firm?', ['a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules'], 0, 'Apply the relevant law using this concept: a firm assessed under rules applicable to partnership income.'), ('In a practical tax scenario, which response shows the strongest understanding of partner share?', ['the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income'], 0, 'Apply the relevant law using this concept: the partner allocation determined after computing firm income.'), ('In a practical tax scenario, which response shows the strongest understanding of firm-level compliance?', ['return and documentation obligations of the partnership', 'a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income'], 0, 'Apply the relevant law using this concept: return and documentation obligations of the partnership.'), ('In a practical tax scenario, which response shows the strongest understanding of partner remuneration?', ['a payment whose deductibility and taxation depend on statutory rules', 'a firm assessed under rules applicable to partnership income', 'the partner allocation determined after computing firm income', 'return and documentation obligations of the partnership'], 0, 'Apply the relevant law using this concept: a payment whose deductibility and taxation depend on statutory rules.')]}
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
