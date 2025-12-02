from edupage_api import Edupage

def test_get_classes():
    school_id = "msu2006"
    edupage = Edupage(school_id)
    
    try:
        print("Fetching classes...")
        classes = edupage.get_classes()
        print(f"Found {len(classes)} classes.")
        for c in classes[:5]:
            print(f"Class: {c.name} (ID: {c.id})")
            
    except Exception as e:
        print(f"Error fetching classes: {e}")

if __name__ == "__main__":
    test_get_classes()
