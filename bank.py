# bank.py

def main():
    greeting = input("Greeting: ").strip().lower()  # remove spaces and ignore case
    
    if greeting.startswith("hello"):
        print("$0")
    elif greeting.startswith("h"):
        print("$20")
    else:
        print("$100")


if __name__ == "__main__":
    main()
