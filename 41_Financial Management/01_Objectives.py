import streamlit as st
st.set_page_config(page_title='Chapter 1 Quiz - Objectives',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 1: Objectives')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('Which objective is most closely associated with shareholder wealth maximisation?', ["Maximising the long-term market value of shareholders' investment", 'Maximising annual sales regardless of margin', 'Minimising all taxes', 'Keeping all cash uninvested'], 0, "Shareholder wealth reflects the long-term value of the shareholders' investment."), ('Which is an investment decision?', ['Choosing between debt and equity', 'Buying a new production line', 'Setting dividend policy', 'Hedging an exchange exposure'], 1, 'Investment decisions concern committing funds to assets or projects.'), ('Which is a financing decision?', ['Selecting a new product', 'Choosing the proportion of debt and equity', 'Estimating project demand', 'Reviewing inventory levels'], 1, 'Financing decisions determine how the business raises funds.'), ('Agency theory mainly examines conflicts between:', ['Customers and suppliers', 'Shareholders and directors', 'Auditors and tax authorities', 'Banks and competitors'], 1, 'Agency theory highlights conflicts between owners and managers.')], 'Medium': [('Why may a heavily geared company be vulnerable in recession?', ['Interest is discretionary', 'Lower cash flows may be insufficient for fixed interest payments', 'Equity automatically disappears', 'Debt reduces operating costs'], 1, 'Debt interest is contractual, so declining cash flows can create financial distress.'), ('Which action best aligns managers with shareholders?', ['Rewarding only revenue growth', 'Linking incentives to sustainable value creation', 'Removing all monitoring', 'Allowing unlimited perks'], 1, 'Well-designed governance and incentives can reduce agency conflict.'), ("A company rejects a positive-value project to protect this year's profit target. This illustrates:", ['Tax neutrality', 'Short-term managerial incentives conflicting with long-term wealth', 'Perfect capital markets', 'Diversification benefit'], 1, 'Short-term performance pressure can conflict with long-term shareholder value.'), ('Which stakeholder is most directly concerned when a highly geared company seeks more borrowing?', ['Lenders', 'Customers only', 'Competitors', 'Former employees'], 0, 'Lenders focus on repayment capacity, security and financial risk.')], 'Hard': [('In a takeover, directors oppose a bid that offers shareholders a substantial premium because their jobs may be lost. What is the key issue?', ['Liquidity risk', 'Agency conflict', 'Translation exposure', 'Capital rationing'], 1, "Management's personal interests may conflict with shareholder wealth."), ('A project increases expected NPV but creates severe environmental damage and regulatory risk. What is the strongest decision approach?', ['Accept solely because NPV is positive', 'Integrate financial value with stakeholder, sustainability and risk impacts', 'Reject every risky project', 'Ignore non-financial effects'], 1, 'Strategic financial management should combine value analysis with material stakeholder and risk consequences.'), ('Which measure most directly supports shareholder wealth rather than accounting profit?', ['Year-end inventory level', 'Present value of expected future cash flows', 'Number of employees', 'Historic revenue'], 1, 'Market value is driven by risk-adjusted future cash flows.'), ('A board chooses equity rather than more debt despite a higher apparent cost. Which reason is most defensible?', ['Dividends are always compulsory', 'Equity can preserve financial flexibility and reduce distress risk', 'Equity has fixed interest', 'Debt has no tax effect'], 1, 'Equity may be preferred when additional debt would create unacceptable financial risk.')]}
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
    if pct>=70:st.success("Well done. You reached the pass mark.")
    else:st.warning("Review the explanations and retry this level.")
    for i,(ans,q) in enumerate(zip(saved,questions),1):
        right=q[1][q[2]]
        with st.expander(f"Question {i}: {'Correct' if ans==right else 'Review'}",expanded=ans!=right):
            st.write("Your answer:",ans or "Not answered");st.write("Correct answer:",right);st.info(q[3])
if st.button("Reset current level",use_container_width=True):
    for i in range(1,len(questions)+1):st.session_state.pop(f"{level}_q{i}",None)
    st.session_state.submitted=False;st.session_state.pop("saved_answers",None);st.rerun()
st.divider()
st.caption("Educational quiz based on the supplied ICAB Financial Management study material.")
