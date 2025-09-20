# Experiment 8: Online Password Attacks Simulation

This project demonstrates two common types of online password attacks as described in the lab manual: a **dictionary attack** and a **brute-force attack**.

## Implementation

A Python script (`password_cracker.py`) was created to simulate these attacks against a hardcoded target password ('sun').

-   **Dictionary Attack**: The script reads from a `wordlist.txt` file and attempts to match each word against the target password. This method is very fast if the target password is a common word found in the list.
-   **Brute-Force Attack**: The script systematically generates and tests every possible combination of characters. To make the demonstration feasible, this simulation was limited to 3-character lowercase words.

## Proof of Execution

The following screenshot shows the output of the script. It clearly demonstrates that the dictionary attack found the password in only 6 attempts, while the brute-force attack required over 12,000 attempts to find the same password. This highlights the efficiency of dictionary attacks against weak, common passwords.

![Execution Output](output.png)