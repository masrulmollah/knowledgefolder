import streamlit as st
st.set_page_config(page_title='Chapter 25 Quiz - Recovery of Tax',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 25: Recovery of Tax')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes tax demand?', ['the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law'], 0, 'tax demand means the legally notified amount due from a taxpayer.'), ('What best describes tax arrears?', ['tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer'], 0, 'tax arrears means tax that remains unpaid after becoming due.'), ('What best describes recovery measure?', ['a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due'], 0, 'recovery measure means a statutory method used to collect unpaid tax.'), ('What best describes certificate proceeding?', ['a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax'], 0, 'certificate proceeding means a formal recovery process available under applicable law.')], 'Medium': [('Which statement correctly applies tax demand in a tax computation or compliance context?', ['the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law'], 0, 'The correct application is: the legally notified amount due from a taxpayer.'), ('Which statement correctly applies tax arrears in a tax computation or compliance context?', ['tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer'], 0, 'The correct application is: tax that remains unpaid after becoming due.'), ('Which statement correctly applies recovery measure in a tax computation or compliance context?', ['a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due'], 0, 'The correct application is: a statutory method used to collect unpaid tax.'), ('Which statement correctly applies certificate proceeding in a tax computation or compliance context?', ['a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax'], 0, 'The correct application is: a formal recovery process available under applicable law.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of tax demand?', ['the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law'], 0, 'Apply the relevant law using this concept: the legally notified amount due from a taxpayer.'), ('In a practical tax scenario, which response shows the strongest understanding of tax arrears?', ['tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer'], 0, 'Apply the relevant law using this concept: tax that remains unpaid after becoming due.'), ('In a practical tax scenario, which response shows the strongest understanding of recovery measure?', ['a statutory method used to collect unpaid tax', 'a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due'], 0, 'Apply the relevant law using this concept: a statutory method used to collect unpaid tax.'), ('In a practical tax scenario, which response shows the strongest understanding of certificate proceeding?', ['a formal recovery process available under applicable law', 'the legally notified amount due from a taxpayer', 'tax that remains unpaid after becoming due', 'a statutory method used to collect unpaid tax'], 0, 'Apply the relevant law using this concept: a formal recovery process available under applicable law.')]}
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
