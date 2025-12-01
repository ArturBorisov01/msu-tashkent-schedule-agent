from edupage_api import Edupage
import inspect

def check_help():
    school_id = "msu2006"
    edupage = Edupage(school_id)
    print(f"Is logged in: {edupage.is_logged_in}")
    
    try:
        print("Help for get_timetable:")
        print(help(edupage.get_timetable))
    except Exception as e:
        print(f"Error getting help: {e}")

    try:
        print("Signature:")
        print(inspect.signature(edupage.get_timetable))
    except Exception as e:
        print(f"Error getting signature: {e}")

if __name__ == "__main__":
    check_help()
