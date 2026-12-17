import random
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

from analysis import (
    ALPHABETS,
    ENGLISH,
    break_caesar,
    break_vigenere,
    letter_freq,
)
from ciphers import caesar, vigenere

SAMPLE_CAESAR = (
    "QNH! R CDANM VH LBN 101 JBBRLWVNWCH RWCX VH ORABC MNPUXHNM FNK JYY. "
    "ONNU OANN CX YJBCN HXDA XFW LRYQNACNGC JWM KANJT RC DBRWP LQR-BZDJANM "
    "JWJUBRBR XA RWMNG XO LXRWLRMNWLN."
)

SAMPLE_VIGENERE = (
    "Ttir xeujqcs aggrfec if g CEE 101 zafogzmdvg gt UIHB Qklti, vprxe U ilxykmqnsmq "
    "Iaqszz ntd Hifmakrq chxukre akwam wutg aggtussqpgl mtsipqs un Oggnoz. Imagkap oe "
    "trgvunf qg hudidl vt a Vuoggkr zosmouow, I qmsgcfoqmq zhq lnovi iztn kykaz mnlhree "
    "aml jxabpdl vz iz a Rbekaylhb jkb mpo ab gnkomm pgn ferb vz luvd. Bb hrqaj i "
    "Pgeeaq kvvhqr vqgnogt z sre, tte swbr sooqmf glx tvmazy-eiw auoffs zononet "
    "rbntdmrc Mamlusg trztqr ezrwuqnbqry ueimo n ihu-spcnxep ssigosfib. Nbx Vugdvrxe, "
    "ut rxyote tgm popteqbrdt unsw pulgmma ntd oolxhzee tgm Vtdqx nn Puizchlrtcq tn "
    "mfziyasm gne deomnzizg jml rezgsp, garzimo bte taql culkakxugbqthk popteq qazo "
    "eeumegl eilxyk Cmerie yhufsa. Skex fqmr zo barbr eogr nea zejt nz ean fhd "
    "avsuxasqbt tmb sw fke tov ipiudabg fiaxer evzh xemogn."
)

st.set_page_config(page_title="Classical Cryptanalysis Tool", layout="wide")
st.title("Classical Cryptanalysis Tool")
st.caption("Breaking Caesar & Vigenère ciphers using Chi-Squared Analysis and Index of Coincidence.")

tab1, tab2, tab3 = st.tabs(["Auto-Break (No Key)", "Encrypt / Decrypt", "Simulation"])

with tab1:
    cipher_type = st.radio("Select Cipher to Break", ["Caesar Cipher", "Vigenère Cipher"], horizontal=True)

    if cipher_type == "Caesar Cipher":
        ct = st.text_area("Ciphertext", value=SAMPLE_CAESAR, height=140, key="caesar_ct")
        if st.button("Break Caesar Cipher", type="primary"):
            shift, pt, scores = break_caesar(ct)
            col1, col2 = st.columns([1, 3])
            col1.metric("Decryption Shift", f"+{shift}")
            col2.success(pt)

            fig1, ax1 = plt.subplots(figsize=(10, 4))
            shifts = np.arange(26)
            ax1.plot(shifts, scores, marker="o", label="Chi-Squared")
            ax1.scatter(shift, scores[shift], color="red", s=60, zorder=5, label=f"Best Shift ({shift})")
            ax1.set_title("Chi-Squared vs. Shift")
            ax1.set_xlabel("Shift")
            ax1.set_ylabel("Chi-Squared")
            ax1.set_xticks(shifts)
            ax1.legend()
            st.pyplot(fig1)

            obs_freq = letter_freq(pt)
            letters = list(ALPHABETS)
            std_vals = [ENGLISH[ch] for ch in letters]
            obs_vals = [obs_freq[ch] for ch in letters]
            x = np.arange(len(letters))
            width = 0.4

            fig2, ax2 = plt.subplots(figsize=(10, 4))
            ax2.bar(x, std_vals, width, label="Standard English (%)")
            ax2.bar(x + width, obs_vals, width, label="Observed (%)")
            ax2.set_xticks(x + width / 2)
            ax2.set_xticklabels(letters)
            ax2.set_title("Standard vs. Observed Letter Frequencies")
            ax2.set_xlabel("Letter")
            ax2.set_ylabel("Frequency (%)")
            ax2.legend()
            st.pyplot(fig2)

    else:
        ct = st.text_area("Ciphertext", value=SAMPLE_VIGENERE, height=180, key="vig_ct")
        max_len = st.slider("Max Candidate Key Length", min_value=5, max_value=30, value=20)
        if st.button("Break Vigenère Cipher", type="primary"):
            key, pt, est_len, ic_vals = break_vigenere(ct, max_key_len=max_len)
            c1, c2 = st.columns(2)
            c1.metric("Estimated Key Length", est_len)
            c2.metric("Recovered Key", key)
            st.success(pt)

            fig, ax = plt.subplots(figsize=(10, 4))
            x = np.arange(1, max_len + 1)
            colors = ["crimson" if i == est_len else "steelblue" for i in x]
            ax.bar(x, ic_vals, color=colors)
            ax.set_title("Average Index of Coincidence vs. Key Length")
            ax.set_xlabel("Key Length")
            ax.set_ylabel("Average IC")
            ax.set_xticks(x)
            st.pyplot(fig)

with tab2:
    mode = st.radio("Mode", ["Encrypt", "Decrypt"], horizontal=True)
    alg = st.selectbox("Algorithm", ["Caesar", "Vigenère"])
    inp = st.text_area("Input Text", value="Attack at dawn!", height=100)
    if alg == "Caesar":
        s = st.number_input("Shift", min_value=0, max_value=25, value=3)
        out = caesar(inp, -s if mode == "Decrypt" else s)
    else:
        k = st.text_input("Key (letters only)", value="LEMON")
        out = vigenere(inp, k, decrypt=(mode == "Decrypt"))
    st.text_area("Output", value=out, height=100)

with tab3:
    st.write("Simulate Vigenère key recovery rate across different text lengths (random 7-letter key).")
    trials = st.slider("Trials per length", min_value=10, max_value=50, value=25)
    if st.button("Run Simulation"):
        base_text = break_vigenere(SAMPLE_VIGENERE)[1]
        corpus = base_text * 3
        lengths = [50, 100, 150, 200, 300, 500, 1000]
        rates = []
        rng = random.Random(291)

        progress = st.progress(0)
        for idx, length in enumerate(lengths):
            hits = 0
            for _ in range(trials):
                key = "".join(rng.choice(ALPHABETS) for _ in range(7))
                start = rng.randint(0, len(corpus) - length - 1)
                sample = corpus[start : start + length]
                enc = vigenere(sample, key)
                guessed_key = break_vigenere(enc)[0]
                if guessed_key == key:
                    hits += 1
            rates.append((hits / trials) * 100)
            progress.progress((idx + 1) / len(lengths))

        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(lengths, rates, marker="o", color="teal", label="Success Rate")
        ax.set_title("Success Rate vs. Text Size")
        ax.set_xlabel("Text Size (characters)")
        ax.set_ylabel("Success Rate (%)")
        ax.set_ylim(-5, 105)
        ax.set_xticks(lengths)
        ax.legend()
        st.pyplot(fig)