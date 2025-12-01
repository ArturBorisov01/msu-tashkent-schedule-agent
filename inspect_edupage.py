from edupage_api import Edupage
import datetime

def inspect_edupage():
    school_id = "msu2006"
    try:
        edupage = Edupage(school_id)
        print("Edupage object initialized.")
        print("Methods available:")
        print([method for method in dir(edupage) if not method.startswith('_')])
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_edupage()
