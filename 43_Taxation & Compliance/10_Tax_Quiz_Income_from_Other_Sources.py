import streamlit as st
st.set_page_config(page_title='Chapter 10 Quiz - Income from Other Sources',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 10: Income from Other Sources')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes other-source income?', ['taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income'], 0, 'other-source income means taxable income not falling within another specified head.'), ('What best describes royalty?', ['consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head'], 0, 'royalty means consideration for use of certain rights or property.'), ('What best describes casual receipt?', ['a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property'], 0, 'casual receipt means a receipt requiring classification by its legal nature rather than its label.'), ('What best describes deductible expense?', ['an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label'], 0, 'deductible expense means an expense allowed only where it meets the conditions for earning the relevant income.')], 'Medium': [('Which statement correctly applies other-source income in a tax computation or compliance context?', ['taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income'], 0, 'The correct application is: taxable income not falling within another specified head.'), ('Which statement correctly applies royalty in a tax computation or compliance context?', ['consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head'], 0, 'The correct application is: consideration for use of certain rights or property.'), ('Which statement correctly applies casual receipt in a tax computation or compliance context?', ['a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property'], 0, 'The correct application is: a receipt requiring classification by its legal nature rather than its label.'), ('Which statement correctly applies deductible expense in a tax computation or compliance context?', ['an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label'], 0, 'The correct application is: an expense allowed only where it meets the conditions for earning the relevant income.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of other-source income?', ['taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income'], 0, 'Apply the relevant law using this concept: taxable income not falling within another specified head.'), ('In a practical tax scenario, which response shows the strongest understanding of royalty?', ['consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head'], 0, 'Apply the relevant law using this concept: consideration for use of certain rights or property.'), ('In a practical tax scenario, which response shows the strongest understanding of casual receipt?', ['a receipt requiring classification by its legal nature rather than its label', 'an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property'], 0, 'Apply the relevant law using this concept: a receipt requiring classification by its legal nature rather than its label.'), ('In a practical tax scenario, which response shows the strongest understanding of deductible expense?', ['an expense allowed only where it meets the conditions for earning the relevant income', 'taxable income not falling within another specified head', 'consideration for use of certain rights or property', 'a receipt requiring classification by its legal nature rather than its label'], 0, 'Apply the relevant law using this concept: an expense allowed only where it meets the conditions for earning the relevant income.')]}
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
