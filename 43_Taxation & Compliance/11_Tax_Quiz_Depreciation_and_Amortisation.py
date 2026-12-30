import streamlit as st
st.set_page_config(page_title='Chapter 11 Quiz - Depreciation and Amortisation',page_icon="🧾",layout="wide")
st.title("🧾 Taxation & Compliance Quiz")
st.subheader('Chapter 11: Depreciation and Amortisation')
st.caption("Select a difficulty level. Each level contains a different question set.")
QUESTION_BANK={'Easy': [('What best describes tax depreciation?', ['a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of'], 0, 'tax depreciation means a statutory deduction for qualifying depreciable assets.'), ('What best describes written-down value?', ['the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets'], 0, 'written-down value means the tax base after relevant depreciation adjustments.'), ('What best describes amortisation?', ['systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments'], 0, 'amortisation means systematic tax relief for qualifying intangible or deferred expenditure.'), ('What best describes balancing adjustment?', ['an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure'], 0, 'balancing adjustment means an adjustment that may arise when a depreciable asset is disposed of.')], 'Medium': [('Which statement correctly applies tax depreciation in a tax computation or compliance context?', ['a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of'], 0, 'The correct application is: a statutory deduction for qualifying depreciable assets.'), ('Which statement correctly applies written-down value in a tax computation or compliance context?', ['the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets'], 0, 'The correct application is: the tax base after relevant depreciation adjustments.'), ('Which statement correctly applies amortisation in a tax computation or compliance context?', ['systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments'], 0, 'The correct application is: systematic tax relief for qualifying intangible or deferred expenditure.'), ('Which statement correctly applies balancing adjustment in a tax computation or compliance context?', ['an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure'], 0, 'The correct application is: an adjustment that may arise when a depreciable asset is disposed of.')], 'Hard': [('In a practical tax scenario, which response shows the strongest understanding of tax depreciation?', ['a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of'], 0, 'Apply the relevant law using this concept: a statutory deduction for qualifying depreciable assets.'), ('In a practical tax scenario, which response shows the strongest understanding of written-down value?', ['the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets'], 0, 'Apply the relevant law using this concept: the tax base after relevant depreciation adjustments.'), ('In a practical tax scenario, which response shows the strongest understanding of amortisation?', ['systematic tax relief for qualifying intangible or deferred expenditure', 'an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments'], 0, 'Apply the relevant law using this concept: systematic tax relief for qualifying intangible or deferred expenditure.'), ('In a practical tax scenario, which response shows the strongest understanding of balancing adjustment?', ['an adjustment that may arise when a depreciable asset is disposed of', 'a statutory deduction for qualifying depreciable assets', 'the tax base after relevant depreciation adjustments', 'systematic tax relief for qualifying intangible or deferred expenditure'], 0, 'Apply the relevant law using this concept: an adjustment that may arise when a depreciable asset is disposed of.')]}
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
