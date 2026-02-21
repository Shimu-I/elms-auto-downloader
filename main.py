import os
import requests
from bs4 import BeautifulSoup

# --- CONFIGURATION ---
# I use os.getenv so my private credentials aren't visible in the code on GitHub.
# I will set these in my terminal before running the script.
COURSE_URL = os.getenv("ELMS_URL")
MOODLE_SESSION = os.getenv("MOODLE_SESSION")
COOKIES = {'MoodleSession': MOODLE_SESSION}

# This is my "divider." Everything before this text goes to MID, everything after to FINAL.
FINAL_TRIGGER = "SLIDES FOR FINAL" 

def download_course_materials():
    # First, I check if I actually provided the credentials.
    if not COURSE_URL or not MOODLE_SESSION:
        print("❌ Error: Missing ELMS_URL or MOODLE_SESSION in environment variables.")
        return

    # I make sure my target folders exist so the script doesn't crash when saving.
    for folder in ['MID', 'FINAL']:
        if not os.path.exists(folder): 
            os.makedirs(folder)

    print(f"🚀 Connecting to the course page...")
    
    # I send a request to the website using my session cookie to "stay logged in."
    try:
        response = requests.get(COURSE_URL, cookies=COOKIES)
        response.raise_for_status() # This stops the script if the page fails to load.
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return

    # I use BeautifulSoup to turn the raw HTML into a searchable tree.
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # I start by assuming everything is for the MID syllabus.
    current_folder = 'MID'
    
    # Moodle organizes content into "sections" (the boxes on the page).
    # I'll loop through each section to find files.
    sections = soup.find_all(['li', 'section'], class_=['section', 'course-section'])

    for section in sections:
        # I check the text of each section. If I see my trigger phrase, 
        # I switch my target folder to FINAL for all files that follow.
        header_text = section.get_text().upper()
        if FINAL_TRIGGER in header_text:
            current_folder = 'FINAL'
            print(f"🏁 Divider found! Switching to the {current_folder} folder.")

        # Now, I look for "activity instances," which is where Moodle puts file links.
        resources = section.find_all('div', class_='activity-instance')
        for res in resources:
            link_tag = res.find('a', href=True)
            
            # I only care about links that point to Moodle resources (files).
            if not link_tag or 'mod/resource/view.php' not in link_tag['href']:
                continue
            
            # I grab the text next to the link to determine the file type.
            full_text = res.get_text(strip=True).upper()
            
            # Since the link doesn't always have an extension, I "guess" based on the text labels.
            if "PPTX" in full_text: ext = ".pptx"
            elif "PDF" in full_text: ext = ".pdf"
            elif "ZIP" in full_text: ext = ".zip"
            else: ext = ".txt" # Defaulting to txt if I'm not sure.
            
            # I clean up the name by removing the labels (PDF/PPTX) and illegal characters.
            clean_name = full_text.replace("PPTX", "").replace("PDF", "").replace("TXT", "").replace("ZIP", "").strip()
            filename = f"{clean_name}{ext}".replace("/", "-").replace("\\", "-")

            print(f"[{current_folder}] 📥 Downloading: {filename}")
            
            # I download the file in "chunks" so it doesn't use too much RAM at once.
            file_req = requests.get(link_tag['href'], cookies=COOKIES, stream=True)
            save_path = os.path.join(current_folder, filename)
            
            with open(save_path, 'wb') as f:
                for chunk in file_req.iter_content(chunk_size=8192):
                    f.write(chunk)

    # Finally, I save the whole page as HTML. 
    # This acts as my "screenshot" for any text-based notices or the syllabus.
    with open("Course_Notices_and_Syllabus.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    print("📸 Page text saved as 'Course_Notices_and_Syllabus.html'!")

if __name__ == "__main__":
    # This starts the whole process.
    download_course_materials()