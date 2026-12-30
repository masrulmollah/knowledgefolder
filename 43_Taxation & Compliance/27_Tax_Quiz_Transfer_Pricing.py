import streamlit as st
st.set_page_config(page_title='Chapter 27 Quiz - Transfer Pricing',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 27: Transfer Pricing')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes arm length principle?', ['pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions'], 0, 'arm length principle means pricing associated-party transactions as independent parties would.'), ('What best describes associated enterprise?', ['an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would'], 0, 'associated enterprise means an enterprise connected through participation, control, or prescribed relationship.'), ('What best describes transfer pricing method?', ['a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship'], 0, 'transfer pricing method means a recognised method used to test arm length outcomes.'), ('What best describes transfer pricing documentation?', ['records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes'], 0, 'transfer pricing documentation means records supporting the nature and pricing of controlled transactions.')], 'Medium': [('Which statement correctly applies arm length principle in a tax computation or compliance context?', ['pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions'], 0, 'The correct application is: pricing associated-party transactions as independent parties would.'), ('Which statement correctly applies associated enterprise in a tax computation or compliance context?', ['an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would'], 0, 'The correct application is: an enterprise connected through participation, control, or prescribed relationship.'), ('Which statement correctly applies transfer pricing method in a tax computation or compliance context?', ['a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship'], 0, 'The correct application is: a recognised method used to test arm length outcomes.'), ('Which statement correctly applies transfer pricing documentation in a tax computation or compliance context?', ['records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes'], 0, 'The correct application is: records supporting the nature and pricing of controlled transactions.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of arm length principle?', ['pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions'], 0, 'Apply the relevant law using this concept: pricing associated-party transactions as independent parties would.'), ('In a practical tax scenario, which response shows the strongest understanding of associated enterprise?', ['an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would'], 0, 'Apply the relevant law using this concept: an enterprise connected through participation, control, or prescribed relationship.'), ('In a practical tax scenario, which response shows the strongest understanding of transfer pricing method?', ['a recognised method used to test arm length outcomes', 'records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship'], 0, 'Apply the relevant law using this concept: a recognised method used to test arm length outcomes.'), ('In a practical tax scenario, which response shows the strongest understanding of transfer pricing documentation?', ['records supporting the nature and pricing of controlled transactions', 'pricing associated-party transactions as independent parties would', 'an enterprise connected through participation, control, or prescribed relationship', 'a recognised method used to test arm length outcomes'], 0, 'Apply the relevant law using this concept: records supporting the nature and pricing of controlled transactions.')]}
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
