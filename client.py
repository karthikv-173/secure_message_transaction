import socket
from caesar_cipher import caesar_encrypt, caesar_decrypt
import hashlib, os

users = []
def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()

def signup():
    print("Sign Up")
    username = input("Enter username: ")
    password = input("Enter password: ")
    if len(username) > 4 and len(password) > 8:
        salt = os.urandom(16).hex()
        hashed_pw = hash_password(password, salt)
        users.append({"username": username, "salt": salt, "hashed_pw": hashed_pw})
        print("Successfully Registered")
    else:
        print("Username/Password too short")

def signin():
    print("Sign In")
    username = input("Enter username: ")
    password = input("Enter password: ")
    for user in users:
        if user["username"] == username:
            hashIP = hash_password(password, user["salt"])
            if hashIP == user["hashed_pw"]:
                print("Successfully Logged In")
                return True
            else:
                print("Unauthorized access")
                return False
    else:
        print(f"No such user {username} found")
        return False
def start_chat():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 5555))
    shift_key = 3

    print("\n💬 Start chatting! Type 'exit' to quit.\n")
    while True:
        message = input("Client: ")
        encrypted_msg = caesar_encrypt(message, shift_key)
        client_socket.send(encrypted_msg.encode())

        if message.lower() == "exit":
            print("🚪 You ended the chat.")
            break

        decrypted_reply = client_socket.recv(1024).decode()
        reply = caesar_decrypt(decrypted_reply, shift_key)

        if reply.lower() == "exit":
            print("🚪 Server ended the chat.")
            break
        print("Server:", reply)

    client_socket.close()

while True:
    print("\n1 -> Sign Up")
    print("2 -> Sign In")
    print("3 -> Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        signup()
    elif choice == '2':
        if signin():
            start_chat()
    elif choice == '3':
        print("👋 Exit")
        break
    else:
        print("❌ Invalid choice")

