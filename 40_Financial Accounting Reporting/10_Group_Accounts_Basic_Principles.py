import streamlit as st
import random
st.set_page_config(page_title='Chapter 10 Quiz - Group Accounts Basic Principles',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 10: Group Accounts Basic Principles')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Control?', ['power over an investee, exposure to variable returns and ability to use power to affect returns', 'ownership of exactly 50% only', 'significant influence only', 'a supply contract only'], 0, 'Control means power over an investee, exposure to variable returns and ability to use power to affect returns.'), ('What best describes Subsidiary?', ['an entity controlled by another entity', 'every associate', 'every joint venture', 'every supplier'], 0, 'Subsidiary means an entity controlled by another entity.'), ('What best describes Non-controlling interest?', ['equity in a subsidiary not attributable to the parent', 'parent debt', 'group revenue', 'associate profit'], 0, 'Non-controlling interest means equity in a subsidiary not attributable to the parent.'), ('What best describes Goodwill on acquisition?', ['consideration plus NCI and prior interest less fair value of identifiable net assets', 'subsidiary revenue less expenses', 'parent equity only', 'cash paid less liabilities only'], 0, 'Goodwill on acquisition means consideration plus NCI and prior interest less fair value of identifiable net assets.')], 'Medium': [('Which treatment correctly applies Control?', ['power over an investee, exposure to variable returns and ability to use power to affect returns', 'ownership of exactly 50% only', 'significant influence only', 'a supply contract only'], 0, 'The correct treatment is power over an investee, exposure to variable returns and ability to use power to affect returns.'), ('Which treatment correctly applies Subsidiary?', ['an entity controlled by another entity', 'every associate', 'every joint venture', 'every supplier'], 0, 'The correct treatment is an entity controlled by another entity.'), ('Which treatment correctly applies Non-controlling interest?', ['equity in a subsidiary not attributable to the parent', 'parent debt', 'group revenue', 'associate profit'], 0, 'The correct treatment is equity in a subsidiary not attributable to the parent.'), ('Which treatment correctly applies Goodwill on acquisition?', ['consideration plus NCI and prior interest less fair value of identifiable net assets', 'subsidiary revenue less expenses', 'parent equity only', 'cash paid less liabilities only'], 0, 'The correct treatment is consideration plus NCI and prior interest less fair value of identifiable net assets.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Control?', ['power over an investee, exposure to variable returns and ability to use power to affect returns', 'ownership of exactly 50% only', 'significant influence only', 'a supply contract only'], 0, 'Apply Control as follows: power over an investee, exposure to variable returns and ability to use power to affect returns.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Subsidiary?', ['an entity controlled by another entity', 'every associate', 'every joint venture', 'every supplier'], 0, 'Apply Subsidiary as follows: an entity controlled by another entity.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Non-controlling interest?', ['equity in a subsidiary not attributable to the parent', 'parent debt', 'group revenue', 'associate profit'], 0, 'Apply Non-controlling interest as follows: equity in a subsidiary not attributable to the parent.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Goodwill on acquisition?', ['consideration plus NCI and prior interest less fair value of identifiable net assets', 'subsidiary revenue less expenses', 'parent equity only', 'cash paid less liabilities only'], 0, 'Apply Goodwill on acquisition as follows: consideration plus NCI and prior interest less fair value of identifiable net assets.')]}
level=st.selectbox("Difficulty level",["Easy","Medium","Hard"],key="level")
questions=QUESTION_BANK[level]
if "quiz_level" not in st.session_state or st.session_state.quiz_level!=level:
    st.session_state.quiz_level=level
    st.session_state.answers={}
    st.session_state.submitted=False
c1,c2,c3=st.columns(3)
c1.metric("Questions",len(questions));c2.metric("Level",level);c3.metric("Pass mark","70%")
st.progress({"Easy":0.33,"Medium":0.66,"Hard":1.0}[level])
with st.form("quiz_form"):
    for i,q in enumerate(questions,start=1):
        prompt,options,correct,explanation=q
        st.markdown(f"### {i}. {prompt}")
        current=st.session_state.answers.get(i)
        selected_index=options.index(current) if current in options else None
        choice=st.radio("Select one answer",options,index=selected_index,key=f"q_{level}_{i}")
        st.session_state.answers[i]=choice
    submitted=st.form_submit_button("Submit quiz",type="primary",use_container_width=True)
if submitted: st.session_state.submitted=True
if st.session_state.submitted:
    score=sum(1 for i,q in enumerate(questions,start=1) if st.session_state.answers.get(i)==q[1][q[2]])
    pct=round(score/len(questions)*100)
    st.divider();st.markdown("## Results")
    r1,r2,r3=st.columns(3)
    r1.metric("Score",f"{score} / {len(questions)}");r2.metric("Percentage",f"{pct}%");r3.metric("Status","Pass" if pct>=70 else "Review & retry")
    if pct>=70: st.success("Well done. You reached the pass mark.")
    else: st.warning("Review the explanations below and try again.")
    for i,q in enumerate(questions,start=1):
        answer=st.session_state.answers.get(i);right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if answer==right else 'Review'}",expanded=answer!=right):
            st.write(f"**Your answer:** {answer or 'Not answered'}");st.write(f"**Correct answer:** {right}");st.info(q[3])
if st.button("Reset this level",use_container_width=True):
    for i in range(1,len(questions)+1): st.session_state.pop(f"q_{level}_{i}",None)
    st.session_state.answers={};st.session_state.submitted=False;st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Financial Accounting and Reporting study material. Refer to current IFRS Standards for professional work.")
