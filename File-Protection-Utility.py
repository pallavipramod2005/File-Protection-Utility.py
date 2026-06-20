import base64

choice = input("Enter E to protect a file or D to restore: ").upper()

if choice == "E":
    text = input("Enter file content: ")
    encoded = base64.b64encode(text.encode()).decode()
    print("Protected Content:")
    print(encoded)

elif choice == "D":
    text = input("Enter protected content: ")
    decoded = base64.b64decode(text.encode()).decode()
    print("Restored Content:")
    print(decoded)

else:
    print("Invalid Choice")
