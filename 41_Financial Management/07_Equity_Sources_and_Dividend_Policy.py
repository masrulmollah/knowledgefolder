import streamlit as st
st.set_page_config(page_title='Chapter 7 Quiz - Equity Sources and Dividend Policy',page_icon="💰",layout="wide")
st.title("💰 Financial Management Quiz")
st.subheader('Chapter 7: Equity Sources and Dividend Policy')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('A rights issue offers new shares primarily to:', ['Existing shareholders', 'Employees only', 'Lenders only', 'Customers'], 0, 'Rights issues give existing owners priority to subscribe.'), ('A bonus issue generally:', ['Capitalises reserves without raising new cash', 'Raises new external cash', 'Creates debt', 'Pays interest'], 0, 'A bonus issue converts reserves into share capital.'), ('Dividend payout ratio compares:', ['Dividend with earnings', 'Debt with equity', 'Revenue with assets', 'Interest with tax'], 0, 'It shows the proportion of earnings distributed.'), ('A scrip dividend is paid in:', ['Additional shares rather than cash', 'Bonds only', 'Inventory', 'Foreign currency only'], 0, 'A scrip dividend preserves cash by issuing shares.')], 'Medium': [('A shareholder owns 1,000 shares. A 1-for-4 rights issue gives rights to buy:', ['200', '250', '400', '1,000'], 1, '1,000/4 = 250 rights shares.'), ('Why may a company retain earnings rather than pay dividends?', ['To finance positive-value investments and preserve cash', 'Because retained earnings are free of opportunity cost', 'To increase debt interest', 'To eliminate shareholders'], 0, 'Retention can fund value-creating investment, though shareholders still require a return.'), ('Dividend irrelevance theory depends on assumptions including:', ['Perfect capital markets and fixed investment policy', 'High taxes and transaction costs', 'No access to capital markets', 'Guaranteed growth'], 0, "Miller and Modigliani's result relies on restrictive perfect-market assumptions."), ('A stable dividend policy may appeal to investors because it:', ['Reduces uncertainty about cash distributions', 'Guarantees share price growth', 'Removes business risk', 'Eliminates tax'], 0, 'Some investors value predictable income.')], 'Hard': [('A share trades cum-rights at 12. A 1-for-3 rights issue is priced at 8. The theoretical ex-rights price is:', ['8', '10', '11', '12'], 2, '(3 x 12 + 1 x 8)/4 = 11.'), ('Using the same data, theoretical value of one right per old share is:', ['0.33', '1.00', '3.00', '4.00'], 1, 'Cum-rights price 12 less TERP 11 = 1 per old share.'), ('A company cuts dividends to fund a positive-NPV project but provides no explanation. What additional risk arises?', ['Negative market signalling and investor uncertainty', 'Automatic wealth destruction', 'No communication effect', 'Lower investment capacity'], 0, 'Unexpected dividend changes can convey adverse information unless clearly explained.'), ('Why is a residual dividend policy potentially volatile?', ['Dividends depend on fluctuating investment needs and available earnings', 'It fixes dividends forever', 'It ignores investment', 'It guarantees cash distributions'], 0, 'Investment is funded first, leaving a varying residual for dividends.')]}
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
