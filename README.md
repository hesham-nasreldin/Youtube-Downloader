# YouTube Video Downloader

A simple web application built with Streamlit and Python that allows users to download YouTube videos in the highest available resolution.

 <!-- Replace with a real screenshot URL -->

## Features

-   **Easy to Use**: Just paste a YouTube video URL and go.
-   **Video Preview**: Displays the video title and thumbnail before downloading.
-   **High-Quality Downloads**: Fetches the highest resolution MP4 stream available.
-   **In-Memory Processing**: Downloads the video to memory before providing a download link, avoiding saving files on the server.
-   **Error Handling**: Gracefully handles invalid URLs or other download issues.

## Installation

To run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repository-name.git
    cd your-repository-name
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Once the installation is complete, you can run the Streamlit application with the following command:

```bash
streamlit run main.py
```

Open your web browser and navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

## Technologies Used

-   **Python**: The core programming language.
-   **Streamlit**: For creating and running the web application.
-   **pytubefix**: A library for downloading YouTube videos.

