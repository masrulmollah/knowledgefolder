import streamlit as st
import random
st.set_page_config(page_title='Chapter 7 Quiz - Leases',page_icon="📊",layout="wide")
st.title("📊 Financial Accounting & Reporting Quiz")
st.subheader('Chapter 7: Leases')
st.caption("Choose a level, answer the questions, then submit to see your score and explanations.")
QUESTION_BANK={'Easy': [('What best describes Right-of-use asset?', ["the lessee's right to use an identified asset during the lease term", 'ownership of the lessor', 'a tax asset', 'a financial guarantee'], 0, "Right-of-use asset means the lessee's right to use an identified asset during the lease term."), ('What best describes Lease liability?', ['present value of unpaid lease payments', 'total undiscounted revenue', 'fair value of inventory', 'share capital'], 0, 'Lease liability means present value of unpaid lease payments.'), ('What best describes Short-term lease exemption?', ['an optional lessee recognition exemption for qualifying leases of 12 months or less', 'mandatory capitalisation', 'exemption for every property lease', 'lessor exemption from revenue'], 0, 'Short-term lease exemption means an optional lessee recognition exemption for qualifying leases of 12 months or less.'), ('What best describes Lease interest?', ['finance expense produced by unwinding the lease liability', 'depreciation of inventory', 'revaluation surplus', 'dividend expense'], 0, 'Lease interest means finance expense produced by unwinding the lease liability.')], 'Medium': [('Which treatment correctly applies Right-of-use asset?', ["the lessee's right to use an identified asset during the lease term", 'ownership of the lessor', 'a tax asset', 'a financial guarantee'], 0, "The correct treatment is the lessee's right to use an identified asset during the lease term."), ('Which treatment correctly applies Lease liability?', ['present value of unpaid lease payments', 'total undiscounted revenue', 'fair value of inventory', 'share capital'], 0, 'The correct treatment is present value of unpaid lease payments.'), ('Which treatment correctly applies Short-term lease exemption?', ['an optional lessee recognition exemption for qualifying leases of 12 months or less', 'mandatory capitalisation', 'exemption for every property lease', 'lessor exemption from revenue'], 0, 'The correct treatment is an optional lessee recognition exemption for qualifying leases of 12 months or less.'), ('Which treatment correctly applies Lease interest?', ['finance expense produced by unwinding the lease liability', 'depreciation of inventory', 'revaluation surplus', 'dividend expense'], 0, 'The correct treatment is finance expense produced by unwinding the lease liability.')], 'Hard': [('In an IFRS reporting scenario, which response shows the strongest understanding of Right-of-use asset?', ["the lessee's right to use an identified asset during the lease term", 'ownership of the lessor', 'a tax asset', 'a financial guarantee'], 0, "Apply Right-of-use asset as follows: the lessee's right to use an identified asset during the lease term."), ('In an IFRS reporting scenario, which response shows the strongest understanding of Lease liability?', ['present value of unpaid lease payments', 'total undiscounted revenue', 'fair value of inventory', 'share capital'], 0, 'Apply Lease liability as follows: present value of unpaid lease payments.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Short-term lease exemption?', ['an optional lessee recognition exemption for qualifying leases of 12 months or less', 'mandatory capitalisation', 'exemption for every property lease', 'lessor exemption from revenue'], 0, 'Apply Short-term lease exemption as follows: an optional lessee recognition exemption for qualifying leases of 12 months or less.'), ('In an IFRS reporting scenario, which response shows the strongest understanding of Lease interest?', ['finance expense produced by unwinding the lease liability', 'depreciation of inventory', 'revaluation surplus', 'dividend expense'], 0, 'Apply Lease interest as follows: finance expense produced by unwinding the lease liability.')]}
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
