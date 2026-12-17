# Classical Cryptanalysis Tool

An interactive web app that encrypts, decrypts, and **auto-breaks** Caesar and Vigenère ciphers without a key using statistical analysis. Built with Python and Streamlit.

> **Live Demo:** https://classical-cryptanalysis-cq9gppmhqgbf9w9jxakcvd.streamlit.app/

## Features
- **Auto-Break (No Key):** Recovers Caesar shifts via Chi-Squared frequency analysis and breaks Vigenère ciphers by estimating key length with the Index of Coincidence (IC).
- **Encrypt / Decrypt:** Test custom plaintexts, shifts, and keywords interactively.
- **Simulation:** Runs multi-trial tests across text lengths to visualize how decryption success rate scales with ciphertext size.

## Tech Stack
- **Python** (`ciphers.py`, `analysis.py`)
- **Streamlit** (`app.py`)
- **NumPy** & **Matplotlib**

## Want the full story?
Open the live app above, switch to **Vigenère Cipher**, and hit **Break** on the default text.
