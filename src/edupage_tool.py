import sys
from playwright.sync_api import sync_playwright
import datetime
from difflib import get_close_matches
from .config import EDUPAGE_URL, EDUPAGE_TIMEOUT

def get_available_groups() -> list[str]:
    """
    Fetches the list of available student groups/classes from Edupage.
    Returns a list of group names.
    """
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            page.goto(EDUPAGE_URL)
            
            # Wait for page to load
            try:
                page.wait_for_selector(".tt-cell", timeout=EDUPAGE_TIMEOUT)
            except:
                pass  # Page might not have cells initially
            
            # Click on "КЛАССЫ" tab
            classes_tab = page.get_by_text("КЛАССЫ")
            if classes_tab.count() > 0:
                classes_tab.first.click()
                page.wait_for_timeout(1000)  # Wait for dropdown to appear
            
            # Find the dropdown menu
            dropdown = page.query_selector(".dropDownPanel.asc-context-menu")
            if not dropdown:
                browser.close()
                return []
            
            # Extract all group names from <li><a> elements
            items = dropdown.query_selector_all("li a")
            groups = []
            for item in items:
                text = item.inner_text().strip()
                if text:
                    groups.append(text)
            
            browser.close()
            return groups
            
    except Exception as e:
        return []

def _fetch_raw_schedule_items(date_str: str, group_name: str = None) -> list[str]:
    """
    Internal function to fetch raw schedule strings.
    Returns a list of strings or raises an Exception.
    
    Args:
        date_str: Date in YYYY-MM-DD format
        group_name: Optional group name to filter schedule
    """
    try:
        target_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

    url = EDUPAGE_URL
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        page.goto(url)
        
        # Wait for initial load
        try:
            page.wait_for_selector(".tt-cell", timeout=EDUPAGE_TIMEOUT)
        except:
            pass
        
        # If group_name is specified, select it
        if group_name:
            # Click on "КЛАССЫ" tab
            classes_tab = page.get_by_text("КЛАССЫ")
            if classes_tab.count() > 0:
                classes_tab.first.click()
                page.wait_for_timeout(1000)
                
                # Find the dropdown and select the group
                dropdown = page.query_selector(".dropDownPanel.asc-context-menu")
                if dropdown:
                    # Get all available groups
                    items = dropdown.query_selector_all("li a")
                    group_texts = [item.inner_text().strip() for item in items]
                    
                    # Fuzzy match to find the best match
                    matches = get_close_matches(group_name, group_texts, n=1, cutoff=0.6)
                    if matches:
                        target_group = matches[0]
                        # Find and click the matching item
                        for item in items:
                            if item.inner_text().strip() == target_group:
                                item.click()
                                page.wait_for_timeout(2000)  # Wait for schedule to load
                                break
                    else:
                        browser.close()
                        raise ValueError(f"Group '{group_name}' not found. Available groups can be fetched with get_available_groups().")
        
        # Wait for timetable to load
        try:
            page.wait_for_selector(".tt-cell", timeout=EDUPAGE_TIMEOUT)
        except:
            browser.close()
            raise Exception("Timetable not found on the page (timeout).")
        
        cells = page.query_selector_all(".tt-cell")
        
        schedule_items = []
        for cell in cells:
            text = cell.inner_text().strip()
            if text:
                clean_text = " ".join(text.split())
                schedule_items.append(clean_text)
        
        browser.close()
        
        return schedule_items

def get_schedule_from_edupage(date_str: str, group_name: str = None) -> str:
    """
    Fetches the schedule from Edupage for MSU Tashkent (msu2006).
    Returns a formatted string.
    
    Args:
        date_str: Date in YYYY-MM-DD format
        group_name: Optional group name (e.g., "Психология 1 курс")
    """
    try:
        items = _fetch_raw_schedule_items(date_str, group_name)
        if not items:
            return "No schedule found for this date (or empty timetable)."
            
        group_info = f" for group '{group_name}'" if group_name else ""
        formatted_schedule = f"Schedule for {date_str}{group_info}:\n"
        for item in items:
            formatted_schedule += f"- {item}\n"
            
        return formatted_schedule
    except Exception as e:
        return f"Error fetching schedule: {str(e)}"

def get_unique_subjects(date_str: str, group_name: str = None) -> list[str]:
    """
    Returns a list of unique subjects found in the schedule.
    
    Args:
        date_str: Date in YYYY-MM-DD format
        group_name: Optional group name
    """
    try:
        items = _fetch_raw_schedule_items(date_str, group_name)
        subjects = set()
        for item in items:
            # Simple heuristic: Subject is usually the text before the first parenthesis
            # e.g. "Math (Room 101)" -> "Math"
            # If no parenthesis, take the whole text.
            if "(" in item:
                subject = item.split("(")[0].strip()
            else:
                subject = item.strip()
            
            if subject:
                subjects.add(subject)
        
        return sorted(list(subjects))
    except Exception as e:
        return []

if __name__ == "__main__":
    import sys
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
    
    def safe_print(text):
        try:
            print(text)
        except UnicodeEncodeError:
            print(text.encode('utf-8', errors='ignore').decode('utf-8'))
    
    # Test 1: Get available groups
    safe_print("=== Available Groups ===")
    groups = get_available_groups()
    for i, group in enumerate(groups[:10], 1):
        safe_print(f"{i}. {group}")
    safe_print(f"... and {len(groups) - 10} more groups\n" if len(groups) > 10 else "")
    
    # Test 2: Get schedule for a specific group
    today = datetime.date.today().strftime("%Y-%m-%d")
    test_group = "Прикладная математика и информатика Магистратура 2 курс"
    
    safe_print(f"=== Schedule for '{test_group}' ===")
    result = get_schedule_from_edupage(today, test_group)
    safe_print(result)
