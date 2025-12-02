from playwright.sync_api import sync_playwright
import time
import sys

# Force UTF-8 encoding for stdout
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def safe_print(text):
    """Print with encoding fallback"""
    try:
        print(text)
    except UnicodeEncodeError:
        print(text.encode('utf-8', errors='ignore').decode('utf-8'))

def inspect_groups():
    url = "https://msu2006.edupage.org/timetable/"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        safe_print(f"Navigating to {url}...")
        page.goto(url)
        
        # Wait for load
        try:
            page.wait_for_selector(".tt-cell", timeout=10000)
            safe_print("Page loaded.")
        except:
            safe_print("Page loaded (timeout waiting for cells).")

        # Look for "Classes" or "КЛАССЫ"
        safe_print("Looking for 'KLASSЫ'...")
        
        # Try to find by text
        classes_tab = page.get_by_text("КЛАССЫ")
        if classes_tab.count() > 0:
            safe_print("Found 'KLASSЫ' element.")
            classes_tab.first.click()
            safe_print("Clicked 'KLASSЫ'. Waiting for dropdown...")
            time.sleep(2)
            
            # Dump page content
            with open("groups_dump.html", "w", encoding="utf-8") as f:
                f.write(page.content())
            safe_print("Saved groups_dump.html")
            
            # Screenshot
            page.screenshot(path="groups_dropdown.png")
            safe_print("Saved groups_dropdown.png")
            
            # Try to find the dropdown/select element
            # Look for common selectors
            selects = page.query_selector_all("select")
            safe_print(f"Found {len(selects)} select elements")
            
            for i, select in enumerate(selects):
                options = select.query_selector_all("option")
                if len(options) > 0:
                    safe_print(f"\nSelect {i} has {len(options)} options:")
                    for opt in options[:5]:
                        text = opt.inner_text()
                        value = opt.get_attribute("value")
                        safe_print(f"  - {text} (value: {value})")
            
        else:
            safe_print("'KLASSЫ' element NOT found.")
            with open("groups_dump_fail.html", "w", encoding="utf-8") as f:
                f.write(page.content())

        browser.close()

if __name__ == "__main__":
    inspect_groups()

