# Python Network Port Scanner

**Developed by:** Jacob Batista  
**GitHub:** [JacobBatista22](https://github.com/JacobBatista22)

---

## Project Overview
A custom-built network reconnaissance tool designed to identify open ports and services on a target host. Developed to move beyond pre-built tools and understand the **TCP/IP stack** and **Socket Programming** at a granular level.

## Features
* **Dynamic Range Scanning:** User-defined target IP and port ranges (1-65535).
* **Service Enumeration:** Automatic service identification using `socket.getservbyport()`.
* **Banner Grabbing:** Captures service headers to identify software versions.
* **Error Handling:** Robust nested `try/except` blocks to handle timeouts and connection resets.

## Cybersecurity Concepts Applied
* **Reconnaissance:** Mapping attack surfaces during the footprinting phase.
* **TCP Handshake:** Practical application of SYN/ACK handshakes via `connect_ex()`.
* **Service Discovery:** Identifying potential vulnerabilities through version detection.