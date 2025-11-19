import streamlit as st
import yt_dlp
import os
import uuid
import time

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="Multi Video Downloader",
    page_icon="📥",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS THEME
# ---------------------------
st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#0f172a 0%,#7c2d12 50%,#0f172a 100%);}
h1, h2, h3, h4, label {color: #fcd34d !important;}
.sidebar .sidebar-content {background-color:#1e293b;}
.stButton > button {
    background: linear-gradient(135deg,#fb923c 0%,#fcd34d 100%);
    color:#0f172a; font-weight:800; border-radius:10px;
}
.stTextInput>div>div>input {
    background: rgba(55,65,81,0.5) !important;
    border:2px solid rgba(251,146,60,0.4) !important;
    border-radius:10px !important;
    color:white !important;
}
.card {
    background:rgba(30,41,59,0.85);
    border:2px solid rgba(251,146,60,0.4);
    padding:1.5rem; border-radius:15px;
}
.platform-box {
    text-align:center; padding:1rem;
    background:rgba(0,0,0,0.2); border-radius:12px;
    cursor:pointer; transition:0.2s;
}
.platform-box:hover {transform:scale(1.03);}
.icon-img {width:50px; margin-bottom:8px;}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# FOLDER SETUP
# ---------------------------
os.makedirs("downloads", exist_ok=True)

# ---------------------------
# PLATFORM ICONS (Flaticon URLs)
# ---------------------------
PLATFORM_ICONS = {
    "Facebook": "https://cdn-icons-png.flaticon.com/512/733/733547.png",
    "Instagram": "https://cdn-icons-png.flaticon.com/512/2111/2111463.png",
    "YouTube": "https://cdn-icons-png.flaticon.com/512/1384/1384060.png"
}

# ---------------------------
# SUPPORTED DOMAINS
# ---------------------------
SUPPORTED = {
    "Facebook": ["facebook.com", "fb.watch"],
    "Instagram": ["instagram.com"],
    "YouTube": ["youtube.com", "youtu.be"]
}

# ---------------------------
# VALIDATION
# ---------------------------
def detect_platform(url):
    url = url.lower()
    for platform, patterns in SUPPORTED.items():
        if any(p in url for p in patterns):
            return platform
    return None

# ---------------------------
# YT-DLP DOWNLOADER
# ---------------------------
def download_video(url):
    file_id = str(uuid.uuid4())
    output_path = f"downloads/{file_id}.mp4"

    ydl_opts = {
        "format": "best",
        "outtmpl": output_path
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return output_path

# ---------------------------
# HEADER UI
# ---------------------------
st.markdown("<h1 style='text-align:center;'>📥 Multi Platform Video Downloader</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;color:#fcd34d;'>Download public Reels & Videos instantly</h4>", unsafe_allow_html=True)
st.write("")

# ---------------------------
# PLATFORM SELECTOR
# ---------------------------
st.markdown("<h3>Select Platform</h3>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Facebook", use_container_width=True):
        st.session_state.platform = "Facebook"
with col2:
    if st.button("Instagram", use_container_width=True):
        st.session_state.platform = "Instagram"
with col3:
    if st.button("YouTube", use_container_width=True):
        st.session_state.platform = "YouTube"

if "platform" not in st.session_state:
    st.session_state.platform = "Facebook"

platform = st.session_state.platform

# ---------------------------
# PLATFORM PREVIEW CARD
# ---------------------------
st.markdown(f"""
<div class='card'>
    <img src="{PLATFORM_ICONS[platform]}" class="icon-img">
    <h3 style="text-align:center;">{platform} Selected</h3>
</div>
""", unsafe_allow_html=True)
st.write("")

# ---------------------------
# URL INPUT
# ---------------------------
url = st.text_input("Paste Video / Reel URL", placeholder="https://...")

# ---------------------------
# DOWNLOAD BUTTON
# ---------------------------
if st.button("⬇️ Download", use_container_width=True):

    if not url.strip():
        st.error("Please enter a valid URL.")
        st.stop()

    detected = detect_platform(url)

    if detected != platform:
        st.error(f"❌ This URL does not belong to {platform}. Detected: {detected or 'Unknown'}")
        st.stop()

    try:
        with st.spinner(f"Downloading from {platform}..."):
            saved = download_video(url)

        file_size = os.path.getsize(saved) / (1024 * 1024)

        st.success("✅ Download complete!")
        st.write(f"**File size:** {file_size:.2f} MB")

        with open(saved, "rb") as f:
            st.download_button(
                label="📥 Save Video",
                data=f,
                file_name=f"{platform}_video.mp4",
                mime="video/mp4",
                use_container_width=True
            )

    except Exception as e:
        st.error(f"❌ Download failed: {e}")

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("""
<br><br>
<div style='text-align:center;color:#fcd34d;'>
⚠️ Download only videos you have rights to use.<br>
Built with ❤️ using Streamlit & yt-dlp.
</div>
""", unsafe_allow_html=True)
