data = {
    1: "a",
    3: "future"
   
}

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    print(data[1])
elif choice == 2:
    print(data[2])
else:
    print("Invalid choice")