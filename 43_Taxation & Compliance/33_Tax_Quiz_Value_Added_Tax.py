import streamlit as st
st.set_page_config(page_title='Chapter 33 Quiz - Value Added Tax',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 33: Value Added Tax')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes value added tax?', ['a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability'], 0, 'value added tax means a consumption tax collected through taxable supplies and the VAT chain.'), ('What best describes input tax?', ['VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain'], 0, 'input tax means VAT incurred on eligible business purchases.'), ('What best describes output tax?', ['VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases'], 0, 'output tax means VAT charged on taxable supplies.'), ('What best describes VAT return?', ['the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies'], 0, 'VAT return means the prescribed periodic statement of supplies, input tax, output tax, and net liability.')], 'Medium': [('Which statement correctly applies value added tax in a tax computation or compliance context?', ['a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability'], 0, 'The correct application is: a consumption tax collected through taxable supplies and the VAT chain.'), ('Which statement correctly applies input tax in a tax computation or compliance context?', ['VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain'], 0, 'The correct application is: VAT incurred on eligible business purchases.'), ('Which statement correctly applies output tax in a tax computation or compliance context?', ['VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases'], 0, 'The correct application is: VAT charged on taxable supplies.'), ('Which statement correctly applies VAT return in a tax computation or compliance context?', ['the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies'], 0, 'The correct application is: the prescribed periodic statement of supplies, input tax, output tax, and net liability.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of value added tax?', ['a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability'], 0, 'Apply the relevant law using this concept: a consumption tax collected through taxable supplies and the VAT chain.'), ('In a practical tax scenario, which response shows the strongest understanding of input tax?', ['VAT incurred on eligible business purchases', 'VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain'], 0, 'Apply the relevant law using this concept: VAT incurred on eligible business purchases.'), ('In a practical tax scenario, which response shows the strongest understanding of output tax?', ['VAT charged on taxable supplies', 'the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases'], 0, 'Apply the relevant law using this concept: VAT charged on taxable supplies.'), ('In a practical tax scenario, which response shows the strongest understanding of VAT return?', ['the prescribed periodic statement of supplies, input tax, output tax, and net liability', 'a consumption tax collected through taxable supplies and the VAT chain', 'VAT incurred on eligible business purchases', 'VAT charged on taxable supplies'], 0, 'Apply the relevant law using this concept: the prescribed periodic statement of supplies, input tax, output tax, and net liability.')]}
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
