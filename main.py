import streamlit as st
from pytubefix import YouTube
import io

st.title("Welcome To My Youtube Video Downloader...")
video_url = st.text_input("Enter Your Video Url")

if video_url:
    try:
        yt = YouTube(video_url)
        st.write(f"**Title:** {yt.title}")
        st.image(yt.thumbnail_url, width=400)

        with st.spinner('Downloading video... Please wait.'):
            stream = yt.streams.get_highest_resolution()

            buffer = io.BytesIO()
            stream.stream_to_buffer(buffer)
            video_data = buffer.getvalue()

        st.success('Download prepared!')

        st.download_button(label="Download Video as MP4", data=video_data, file_name=f"{yt.title}.mp4",mime="video/mp4")

    except Exception as e:
        st.error(f"An error occurred: {e}")
