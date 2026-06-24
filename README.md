# Python Chat Application using Sockets

## Project Title
Python Chat Application using Socket Programming and Tkinter

## Description
This project is a simple Chat Application developed using Python Socket Programming and Tkinter GUI. It demonstrates communication between a server and a client over a network using TCP sockets.

The application allows users to send and receive messages through a graphical user interface.

## Features
- Client-Server Communication
- GUI using Tkinter
- Send Messages
- Receive Messages
- TCP Socket Programming
- Beginner-Friendly Project

## Technologies Used
- Python 3
- Socket Module
- Tkinter

## Project Structure

Assignment17_ChatApp/

├── server.py

├── client.py

├── layout.py

├── README.md

└── .gitignore

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Assignment17_ChatApp.git
cd Assignment17_ChatApp
```

### Step 2: Run the Server

Open Terminal 1 and execute:

```bash
python server.py
```

You should see:

```text
Waiting for client connection...
```

### Step 3: Run the Client

Open Terminal 2 and execute:

```bash
python client.py
```

### Step 4: Start Chatting

1. Type a message in the text box.
2. Click the Send button.
3. Messages will be transmitted through the socket connection.
4. The receiver can view incoming messages.

## How It Works

### Server
- Creates a socket.
- Binds to localhost and port 9999.
- Waits for incoming client connections.
- Receives and sends messages.

### Client
- Connects to the server using localhost.
- Sends messages entered by the user.
- Receives messages from the server.

### GUI
- Built using Tkinter.
- Provides a simple interface for communication.

## Example Communication

Server:

```text
Hello Client
```

Client:

```text
Hello Server
```

## Learning Outcomes

This project helps understand:

- Socket Programming in Python
- Client-Server Architecture
- TCP/IP Communication
- GUI Development with Tkinter
- Network Programming Basics

## Future Improvements

- Multiple Client Support
- Chat History
- User Authentication
- Private Messaging
- File Sharing

## Author

Rajath K Naik

## License

This project is created for educational purposes and assignment submission.
