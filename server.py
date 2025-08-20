import socket 
from caesar_cipher import caesar_encrypt, caesar_decrypt 
 
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
server_socket.bind(('127.0.0.1', 5555)) 
server_socket.listen(1) 
 
print("Server is listening...") 
conn, addr = server_socket.accept() 
print("Connected to:", addr) 
 
shift_key = 3 
 
while True: 
   message = conn.recv(1024).decode() 
   if not message: 
       break 
 
   if message.lower() == "exit": 
       print("Client ended the chat.") 
       break 
 
   decrypted_message = caesar_decrypt(message, shift_key) 
   print("Client:", decrypted_message) 
   print("Cipher Text: ",message)
 
   reply = input("Server: ") 
   encrypted_message = caesar_encrypt(reply, shift_key) 
   conn.send(encrypted_message.encode()) 
 
   if reply.lower() == "exit": 
       print("Server ended the chat.") 
       break 
 
conn.close() 
server_socket.close() 