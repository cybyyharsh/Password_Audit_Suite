# Password Cracking & Credential Audit Suite

## 📌 Project Overview
This project implements a practical cybersecurity toolkit for auditing password security in authorized laboratory environments.  
It demonstrates both red team (attack simulation) and blue team (defensive analysis) techniques.

## 🔧 Features
- Custom dictionary generator with mutation rules  
- Linux password hash extraction using unshadow  
- Dictionary-based password cracking using John the Ripper  
- Password strength analyzer (entropy & complexity based)  
- Ethical and controlled laboratory methodology  

## 🛠 Tools & Technologies
- Kali Linux  
- Python 3  
- John the Ripper  
- Passlib  
- Linux PAM / shadow authentication  

## ⚙ Modules Implemented

### 1. Dictionary Generator
Generates realistic password wordlists using:
- Names  
- Years  
- Symbols  
- Leet-speak mutations  

### 2. Hash Extraction
- Extracts Linux shadow hashes  
- Converts to John-compatible format using unshadow  
- Identifies hash algorithms (yescrypt, SHA-512)  

### 3. Attack Simulation
- Dictionary attack using John the Ripper  
- Demonstrates vulnerability of weak passwords  
- Shows resistance of modern hashing algorithms  

### 4. Password Strength Analyzer
- Entropy calculation  
- Complexity checks  
- Weak / Medium / Strong rating  
- Security recommendations  

## 📊 Sample Result
- Cracked Password: `amit2000`  
- Hash Algorithm: SHA-512  
- Strength Rating: WEAK  
- Crack Time: < 1 second  

## 🔐 Ethical Notice
All experiments were conducted strictly in authorized laboratory environments on test accounts.  
No real user credentials or production systems were targeted.

## 🎯 Learning Outcomes
- Understanding of password storage and hashing  
- Ethical password cracking methodology  
- Authentication auditing techniques  
- Red team vs blue team security practices  

## 👤 Author
Harsh (cybyyharsh)  
Cybersecurity Student / Enthusiast  
