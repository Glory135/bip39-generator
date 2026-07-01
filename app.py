import streamlit as st
from generator import generate_mnemonic, load_wordlist

st.set_page_config(
    page_title="BIP-39 Generator",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 BIP-39 Phrase Generator")

st.info(
    "⚠️ **Educational purposes only.** "
    "Do **NOT** use generated phrases to store real cryptocurrency."
)

word_count = st.selectbox(
    "Phrase Length",
    [12, 15, 18, 21, 24]
)

show_details = st.checkbox(
    "Show entropy and checksum",
    value=False
)

entropy_map = {
    12:128,
    15:160,
    18:192,
    21:224,
    24:256
}

if st.button("Generate Phrase", use_container_width=True):

    wordlist = load_wordlist("wordlist.txt")

    result = generate_mnemonic(
        wordlist,
        entropy_map[word_count]
    )

    st.success("Mnemonic Generated!")

    # st.text_area(
    #     "Recovery Phrase",
    #     result["mnemonic"],
    #     height=120
    # )

    # st.caption(
    #     "Select the phrase above and press **Ctrl+C** (or Cmd+C on macOS) to copy it."
    # )

    st.code(result["mnemonic"], language="text", height=70)

    if show_details:

        st.divider()

        st.subheader("Generation Details")

        st.write("**Entropy (Hex)**")

        st.code(result["entropy_hex"])

        st.write("**Entropy (Binary)**")

        st.code(result["entropy_binary"])

        st.write("**Checksum Bits**")

        st.code(result["checksum"])