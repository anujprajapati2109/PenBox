import sys

def main():
    try:
        if len(sys.argv) > 1 and sys.argv[1].lower() == "pro":
            from anujscan import gui
            gui.run_gui()
        else:
            from anujscan import main
            main.main()
    except Exception as e:
        if len(sys.argv) > 1 and sys.argv[1].lower() == "pro":
            print("[!] Failed to launch GUI:", e)
        else:
            print("[!] Failed to launch CLI:", e)

if __name__ == "__main__":
    main()
