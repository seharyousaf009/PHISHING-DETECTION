import streamlit as st

from detector import check

st.set_page_config(page_title="Phishing Detection System")
st.title("Phishing Detection System")
st.caption("Information Security Project | Machine Learning URL analysis")

with st.form("scan"):
    url = st.text_input("Enter website URL", placeholder="https://example.com")
    submitted = st.form_submit_button("Scan URL", type="primary")

if submitted:
    verdict, score, reason = check(url)
    show = {"LIKELY PHISHING": st.error, "SUSPICIOUS": st.warning,
            "INVALID": st.info}.get(verdict, st.success)
    show(f"**{verdict}**")
    if score is not None:
        st.metric("Phishing score", f"{score:.0%}")
        st.progress(score)
    st.text(reason)

st.divider()
st.caption("Estimate only, not a guarantee of safety. Only the hostname is "
           "analysed; page content and URL path are not checked.")
