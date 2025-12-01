from edupage_api import Edupage
import datetime

def test_edupage_connection():
    school_id = "msu2006"
    print(f"Attempting to connect to {school_id}...")
    
    try:
        # Initialize Edupage without credentials for public access
        edupage = Edupage(school_id)
        
        # Try to login anonymously (some implementations might require this or just work)
        # If the library strictly requires login, this might fail immediately.
        # Let's see what methods are available for public data.
        
        print("Edupage object initialized.")
        
        # Try to get today's date
        today = datetime.date.today()
        print(f"Fetching timetable for {today}...")
        
        # This is a guess at the API usage based on common patterns. 
        # If this fails, we'll know we need to look deeper or switch strategies.
        # The library usually has a method like get_timetable() or similar.
        # Let's try to inspect what we can get.
        
        # Note: The standard edupage-api often requires login. 
        # If this throws an error about missing credentials, we know Strategy A (public) failed.
        try:
            timetable = edupage.get_timetable(today)
            print("Timetable fetched successfully!")
            print(timetable)
        except Exception as e:
            print(f"Failed to fetch timetable: {e}")
            
    except Exception as e:
        print(f"General error: {e}")

if __name__ == "__main__":
    test_edupage_connection()
