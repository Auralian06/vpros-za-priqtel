import streamlit as st

st.title("Bi li mi skochila?")

if "broi_no" not in st.session_state:
    st.session_state.broi_no = 0

def natisni_no():
    st.session_state.broi_no += 1

yes_golemina = 1.0 + (st.session_state.broi_no * 0.5)
no_golemina = 1.0 - (st.session_state.broi_no * 0.3)

st.markdown(
    f"""
    <style>
    /* Първа колона (бутонът YES) */
    div[data-testid="stColumn"]:nth-child(1) button, 
    div[data-testid="column"]:nth-of-type(1) button {{
        transform: scale({yes_golemina}) !important;
        transform-origin: left center !important;
        transition: all 0.3s ease-in-out !important;
        background-color: #4CAF50 !important; 
        color: white !important;
        border: none !important;
    }}
    
    /* Втора колона (бутонът NO) */
    div[data-testid="stColumn"]:nth-child(2) button, 
    div[data-testid="column"]:nth-of-type(2) button {{
        transform: scale({no_golemina}) !important;
        transform-origin: left center !important;
        transition: all 0.3s ease-in-out !important;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

kolona1, kolona2 = st.columns(2)

with kolona1:
    if st.button("YES", key="btn_yes"):
        st.balloons()
        st.image("snimka.jpg")

with kolona2:
    if st.session_state.broi_no < 3:
      
        tekst_no = "NO"
        if st.session_state.broi_no == 1:
            tekst_no = "Сигурна ли си?"
        elif st.session_state.broi_no == 2:
            tekst_no = "Ама наистина ли?!"
            
        st.button(tekst_no, on_click=natisni_no, key="btn_no")