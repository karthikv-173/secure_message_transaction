Secure Console Chat App with Login and Encryption
Overview

This is a console-based chat application implemented in Python, featuring client-server communication. The system provides user authentication and message encryption using the Caesar Cipher technique to ensure secure communication.

Features

User Authentication: Users can sign up and log in with a secure hashed password using SHA-256 with salt.

Encrypted Messaging: Messages between the client and server are encrypted with Caesar Cipher before transmission.

Client-Server Communication: Supports real-time messaging using Python sockets.

Exit Handling: Users can end the chat gracefully with the command exit.

Requirements

Python 3.x

socket (standard library)

hashlib (standard library)

Optional: os for generating salts

Folder Structure

/SecureChatApp
│── client.py           # Client-side program
│── server.py           # Server-side program
│── caesar_cipher.py    # Caesar Cipher encryption/decryption module
│── README.md           # Project documentation

How to Run

Start the Server:
python server.py

Start the Client:
python client.py

Sign Up / Sign In:

Follow prompts to create a new user or log in with existing credentials.

Chat:

Type messages and press Enter to send.

Type exit to end the chat.

How It Works

The server listens for incoming client connections.

Users sign up with a username and password, which is hashed and stored in memory.

When logging in, the entered password is hashed and compared with the stored hash.

Messages are encrypted with Caesar Cipher on the sender side and decrypted on the receiver side.

Communication continues in real-time until either party types exit.

Encryption Technique

Caesar Cipher: A substitution cipher that shifts letters by a fixed number (shift key).

Example: Shift key = 3

Plain: HELLO

Encrypted: KHOOR

Future Enhancements

Add multiple client support using threading.

Integrate more secure encryption like AES or Fernet.

Store user credentials in a database instead of memory.

Add file sharing between clients.

Author
Karthik V
