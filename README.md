
# 🎓 eLMS Smart Course Downloader & Sorter

## 📌 Project Overview
This Python script is an automation tool designed to scrape and download academic materials from Moodle-based Learning Management Systems (specifically tested on **UIU eLMS**). 

Instead of a messy pile of files, this script acts like a digital librarian—identifying the course structure and automatically sorting files into **MID** and **FINAL** folders based on custom triggers.

## ✨ Key Features
* **Intelligent Sorting**: Automatically detects a "divider" (e.g., "Slides for Final") to switch download destinations mid-process.
* **Auto-Extension Repair**: Detects file types (`.pdf`, `.pptx`, `.zip`, `.txt`) from page labels and fixes filenames that are missing extensions.
* **Offline Snapshot**: Saves the entire page's text, notices, and syllabus as a clean `.html` file for offline reference.
* **Environment Security**: Uses system environment variables to handle URLs and Cookies, ensuring your private academic credentials never leak into your code.



## 🛠️ Installation & Setup

### 1. Set Up a Virtual Environment (Recommended)
Keep your project isolated and clean:
```bash
# Create the environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Activate it (macOS/Linux)
source venv/bin/activate

```

### 2. Install Dependencies

```bash
pip install requests beautifulsoup4

```

---

## 🚀 How to Use

### Step 1: Extract your Session Cookie

1. Log in to your **eLMS** portal in Chrome or Edge.
2. Press `F12` and navigate to the **Application** tab.
3. Under **Cookies** (left sidebar), click the school's URL.
4. Copy the long value for the row named `MoodleSession`.

### Step 2: Configure System Variables

To keep your script professional and safe, set these in your terminal before running the script:

**Windows (PowerShell):**

```powershell
$env:ELMS_URL="[https://elms.uiu.ac.bd/course/view.php?id=YOUR_ID](https://elms.uiu.ac.bd/course/view.php?id=YOUR_ID)"
$env:MOODLE_SESSION="your_copied_session_cookie"

```

**macOS/Linux:**

```bash
export ELMS_URL="[https://elms.uiu.ac.bd/course/view.php?id=YOUR_ID](https://elms.uiu.ac.bd/course/view.php?id=YOUR_ID)"
export MOODLE_SESSION="your_copied_session_cookie"

```

### Step 3: Run the Script

```bash
python main.py

```

---

## 📂 Understanding the Code

* **Authentication**: The script uses `requests.get()` with your session cookie to bypass login screens.
* **HTML Parsing**: `BeautifulSoup` identifies `activity-instance` divs to find files while ignoring decorative images or buttons.
* **The Folder Toggle**: A simple logic check monitors for the string `SLIDES FOR FINAL`. Once found, it updates the `current_folder` variable, ensuring all subsequent downloads are routed to the `FINAL` directory.
* **Memory Efficiency**: Uses `stream=True` to download files in small chunks, preventing crashes on low-RAM devices during large downloads.

---

## 🛡️ Privacy & Security

This repository includes a `.gitignore` file. It is configured to ignore:

* `MID/` and `FINAL/` folders
* `.html` snapshots
* `venv/` folders

This ensures that only the code is shared, while your personal academic documents and private session tokens remain on your local machine.

```

```