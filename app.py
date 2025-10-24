import streamlit as st
from steganography import hide, reveal

st.set_page_config(
    page_title="Image Steganography",
    page_icon="🎨",
    layout="centered"
)

st.markdown(
    """
    <h1 style='text-align: center; color: #6C63FF;'>🎨 Image Steganography Tool</h1>
    <p style='text-align: center; color: gray;'>
        Hide and reveal secret messages inside images securely 🔒
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# Sidebar navigation
option = st.sidebar.radio("Choose an Action", ["🔐 Hide Message", "🔓 Reveal Message"])

if option == "🔐 Hide Message":
    st.subheader("🔐 Hide a Message Inside an Image")

    uploaded_file = st.file_uploader("Upload an image (PNG format)", type=["png", "jpg", "jpeg"])
    message = st.text_area("Enter the secret message:")

    hide_clicked = st.button("Hide Message")

    if hide_clicked:
        if not uploaded_file:
            st.warning("⚠️ Please upload an image first.")
        elif not message.strip():
            st.warning("⚠️ Please enter a message to hide.")
        else:
            with st.spinner("Hiding your secret message..."):
                output_image = hide(uploaded_file, message)
                st.success("✅ Message hidden successfully!")

                st.image(output_image, caption="Stego Image", use_container_width=True)
                st.download_button(
                    label="📥 Download Image with Hidden Message",
                    data=output_image,
                    file_name="hidden_message.png",
                    mime="image/png"
                )

elif option == "🔓 Reveal Message":
    st.subheader("🔓 Reveal a Hidden Message from an Image")

    uploaded_file = st.file_uploader("Upload the stego image (PNG format)", type=["png", "jpg", "jpeg"])

    if uploaded_file:
        if st.button("Reveal Message"):
            with st.spinner("Extracting hidden message..."):
                try:
                    hidden_text = reveal(uploaded_file)
                    st.success("✅ Hidden message found!")
                    st.text_area("Revealed Message:", hidden_text, height=150)
                except Exception as e:
                    st.error("❌ Could not extract any message. Try another image.")
