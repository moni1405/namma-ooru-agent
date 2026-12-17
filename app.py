import streamlit as st

st.title(" Namma Ooru Agent")
st.subheader("Team INNOVIX - Action Over Advice")
st.write("Farmer Tamil la pesunga, Agent vela seiyum")

user_input = st.text_input("Farmer pesuradhu:", value="En thakkali chedi la karuppu pulli iruku")
photo = st.file_uploader("Leaf Photo Upload Pannunga", type=["jpg", "png", "jpeg"])

if st.button("Agent ah Start Pannu"):
    if photo:
        st.image(photo, caption="Uploaded Leaf Photo")
    st.info("Orchestrator Agent: Intent - Crop Disease")
    st.success("Crop Doctor Agent: Leaf Spot Disease. Medicine: Mancozeb 2g / 1L thanni")
    st.success("Market Agent: Namakkal Shop Rs.250 - WhatsApp Order Ready")
    st.success("Scheme Agent: PM-KISAN Rs.2000 Pending Iruku")
    st.warning("Tamil Voice: Order Pannalama?")
    st.button("Aama, Order Pannu")
