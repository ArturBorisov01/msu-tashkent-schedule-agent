from playwright.sync_api import sync_playwright
import time

def test_playwright():
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        url = "https://msu2006.edupage.org/timetable/"
        print(f"Navigating to {url}...")
        page.goto(url)
        
        try:
            title = page.title()
            print(f"Page loaded. Title: {title.encode('utf-8', errors='ignore').decode('utf-8')}")
        except Exception as e:
            print(f"Could not print title: {e}")
        
        # Wait for timetable container
        try:
            # Edupage usually has a container for the timetable. 
            # We'll wait for something that looks like a cell or the main table.
            # .tt-cell is common for Edupage timetables.
            page.wait_for_selector(".tt-cell", timeout=10000)
            print("Timetable cells found.")
            
            # Extract cells
            cells = page.query_selector_all(".tt-cell")
            print(f"Found {len(cells)} cells.")
            
            for i, cell in enumerate(cells[:5]):
                text = cell.inner_text()
                print(f"Cell {i}: {text.encode('utf-8', errors='ignore').decode('utf-8')}")
                
        except Exception as e:
            print(f"Timetable cells NOT found or error: {e}")
            # Dump some HTML to debug
            with open("page_dump.html", "w", encoding="utf-8") as f:
                f.write(page.content())
            print("Saved page_dump.html")

        browser.close()

if __name__ == "__main__":
    test_playwright()
