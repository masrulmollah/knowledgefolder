import streamlit as st
import random
st.set_page_config(page_title='Chapter 6 Quiz - Revenue and Inventories',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 6: Revenue and Inventories')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Revenue recognition principle?', ['recognising revenue as control of promised goods or services transfers', 'recognising on cash receipt only', 'recognising when production starts', 'recognising on contract signature in every case'], 0, 'Revenue recognition principle means recognising revenue as control of promised goods or services transfers.'), ('What best describes Transaction price?', ['consideration expected in exchange for promised goods or services', 'production cost', 'list price in every case', 'carrying amount of inventory'], 0, 'Transaction price means consideration expected in exchange for promised goods or services.'), ('What best describes Inventory measurement?', ['lower of cost and net realisable value', 'higher of cost and NRV', 'fair value in every case', 'selling price only'], 0, 'Inventory measurement means lower of cost and net realisable value.'), ('What best describes Cost of inventories?', ['purchase, conversion and other costs to bring inventory to present location and condition', 'abnormal waste always', 'selling costs always', 'general administration unrelated to production'], 0, 'Cost of inventories means purchase, conversion and other costs to bring inventory to present location and condition.')], 'Medium': [('Which treatment correctly applies Revenue recognition principle?', ['recognising revenue as control of promised goods or services transfers', 'recognising on cash receipt only', 'recognising when production starts', 'recognising on contract signature in every case'], 0, 'The correct treatment is recognising revenue as control of promised goods or services transfers.'), ('Which treatment correctly applies Transaction price?', ['consideration expected in exchange for promised goods or services', 'production cost', 'list price in every case', 'carrying amount of inventory'], 0, 'The correct treatment is consideration expected in exchange for promised goods or services.'), ('Which treatment correctly applies Inventory measurement?', ['lower of cost and net realisable value', 'higher of cost and NRV', 'fair value in every case', 'selling price only'], 0, 'The correct treatment is lower of cost and net realisable value.'), ('Which treatment correctly applies Cost of inventories?', ['purchase, conversion and other costs to bring inventory to present location and condition', 'abnormal waste always', 'selling costs always', 'general administration unrelated to production'], 0, 'The correct treatment is purchase, conversion and other costs to bring inventory to present location and condition.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Revenue recognition principle?', ['recognising revenue as control of promised goods or services transfers', 'recognising on cash receipt only', 'recognising when production starts', 'recognising on contract signature in every case'], 0, 'Apply Revenue recognition principle as follows: recognising revenue as control of promised goods or services transfers.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Transaction price?', ['consideration expected in exchange for promised goods or services', 'production cost', 'list price in every case', 'carrying amount of inventory'], 0, 'Apply Transaction price as follows: consideration expected in exchange for promised goods or services.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Inventory measurement?', ['lower of cost and net realisable value', 'higher of cost and NRV', 'fair value in every case', 'selling price only'], 0, 'Apply Inventory measurement as follows: lower of cost and net realisable value.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Cost of inventories?', ['purchase, conversion and other costs to bring inventory to present location and condition', 'abnormal waste always', 'selling costs always', 'general administration unrelated to production'], 0, 'Apply Cost of inventories as follows: purchase, conversion and other costs to bring inventory to present location and condition.')]}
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
