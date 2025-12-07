# 🚀 P2P Configuration Data Sharer (P2P 配置資訊共享器)

This project implements a **Peer-to-Peer (P2P)** application using **Python's TCP sockets** to allow nodes to request and share local configuration data, suitable for internal company environment synchronization.

---

## ✨ Project Highlights (專案亮點)

This project satisfies all mandatory requirements and successfully implements one stretch challenge:

| Category | Description | Status |
| :--- | :--- | :--- |
| **P2P Basics** | Peer can listen, connect, send request, process response, and handle disconnections. | ✅ Completed |
| **Stretch Challenge 3** | **Obtain information from a local file** in response to a request. (Reading data from `config.json`) | ✅ Completed |

---

## ⚙️ Instructions for Build and Use (建立與使用指南)

### Steps to build and/or run the software (建置與運行步驟):

1.  **Preparation**: Ensure you have **Python 3.x** installed.
2.  **Create Configuration File**: Create a file named **`config.json`** in the same directory.
    * *Example `config.json` content:*
        ```json
        {
            "app_name": "P2P Sharer",
            "version": "1.0",
            "log_level": "DEBUG"
        }
        ```
3.  **Run Peer 1 (Port 3000)**: Open the first terminal and execute:
    ```bash
    python p2p_config_peer.py
    ```
4.  **Run Peer 2 (Port 3001)**: Open a second terminal and specify a different port using a command-line argument:
    ```bash
    python p2p_config_peer.py 3001
    ```
    *(This uses the `sys.argv` feature implemented for easy testing of multiple peers.)*

### Instructions for using the software (軟體使用說明):

1.  **Observe Listening**: Both terminals should show `[STATUS] Server Listening on 127.0.0.1:<PORT> ...`.
2.  **Initiate Request**: In **Peer 2's terminal** (Port 3001), enter the request command.
3.  **Enter Command Example**:
    ```
    GET_CONFIG_VALUE version
    ```
4.  **Enter Target Port**: When prompted, enter the listening port of **Peer 1** (`3000`):
    ```
     -> Please enter the target Peer's Port (e.g., 3000): 3000
    ```
5.  **Verify Communication**: Peer 2 will display the `[CLIENT] Received response` containing the version number from Peer 1's `config.json`.

---

## 💻 Development Environment (開發環境)

To recreate the development environment, you need the following software and/or libraries:

* **Python 3.x** (Standard Python installation)
* **Standard Python Libraries**: `socket`, `threading`, `json`, `os`, `sys` (No external packages required)

---

## 🔗 Useful Websites to Learn More (實用網站資源)

I found these websites useful in developing this software:

* [Python Socket Programming HOWTO](https://docs.python.org/3/howto/sockets.html) - Official documentation on Python's `socket` library.
* [Python Threading Tutorial](https://docs.python.org/3/library/threading.html) - Understanding concurrency for simultaneous server/client roles.
* [Peer-to-Peer Computing—TutorialsPoint](https://www.tutorialspoint.com/p2p/index.htm) - Overview of P2P architectural concepts.

---

## 📈 Future Work (未來工作規劃)

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] **Support Multiple Request Types**: Implement commands like `GET_ALL_CONFIG` and `PEER_INFO` to satisfy the first stretch challenge.
* [ ] **Handle Peer Discovery**: Implement a basic discovery mechanism to locate peers without manual Port input.
* [ ] **Error Handling**: Add more robust error handling and logging for production readiness.