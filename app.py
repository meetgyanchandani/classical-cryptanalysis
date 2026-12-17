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
    "XPPE XP LE ESP WTMCLCJ LQEPC ESP WLM ZY QCTOLJ. MCTYR JZFC WLAEZA, "
    "L NSLCRPC LYO ESP ACTYEZFE ZQ ACZMWPX QTGP. OZ YZE EPWW LYJZYP ESP "
    "ALDDHZCO QZC ESP DSLCPO QZWOPC; TE TD HCTEEPY ZY ESP MLNV ZQ ESP "
    "LEEPYOLYNP DSPPE, FYOPC ESP NZQQPP  ELTY. TQ ESP WTMCLCJ TD NWZDPO, "
    "HLTE QZC XP YPLC ESP ZWO MLYJLY ECPP."
)

SAMPLE_VIGENERE = (
    "XVR GUFRW JEAGIEALS GUS PAWHRE MBM OAIR XHKA BEBYRF DAF XBBOU AF YS "
    "PZPFSES VFKEPUWSXYAOYS, GZL IAQSPAWHREOODL CVCVRJ. PT JNG QWZCEVPRV "
    "IY TVCISU BNGHVKAA ORZYSZO VA 1553, PHL OIFGCEQ NAIR HUW JRRQWG LV "
    "BYNWFW KE IVURFLRR. VHF KARRAUGZ ZERZSQ GIVVBIF. LOE FNAR DLTGRF BX "
    "AHR ZSFKHGR VG UAKDRA PL VPFSRFRFA SUVTGK HT QVTSWYEAG DBKPTVBBF, KV "
    "TUR GVEWLR YSGLLR PBIALPNT GVNL KESROGK H CNRGNJ JICUSE SWPRNFF LV "
    "BR HGRDLSF. GVR OLAXASFK PS GUS XWF IGFSYX. IEPNIFW AHR XSLOVRQ "
    "ESCWHTF, RJRJF LRGHRJ AHNG GVLZ UAQSE LOE FNAR CLY YRHGWY IF "
    "FVVXAEQ OM GZL SNZS NEVUAG, OAV LAPU CS LOOFR QBDBMAF WF FVTUVBT "
    "EVRR GVNF H CNRGNJ JICUSE AU DVFUHAZE. PUOEDLS ONPOSNE FNK GZPS "
    "NECHFK 1854 BHG BRNLR CHPYAZHRQ WG, SUD SEWRVYIPU YNKPSXV DHTSIFUSQ "
    "S NEARFND HTGNQX AU 1863. YBHF CJVGENA USZ JHFH EWWENGSQ LOEVE KBJR "
    "IA N TESJTVBB BX H SRPCAV. AHR YSFKVN UNG BMALVISQ LOE PVDUWY: A "
    "FRQEWA TUNH EWWENGG YWHKF VBSGYMNGWBF, HNQ N QYWCEE VRRS PS ABH N "
    "HYOBS CS KLCHEWGQ. TOQRFA UPPURFF SYE GEIFLLD BAZL SMTRE MRSYS BS "
    "DHTSIP NHGSJK OL DRGWLR GFLAUG IRFL ZHRQ GC OJLAX GVRE. ZIAPS LGB "
    "AER FRSKIAT HUAZ SRAHRFJE, URFR AZ OAR ZNKA QHRGGAVN SBF LGBR "
    "SVBQAUGF: JVNL LXNPHYQ DOHYR LGB HNIS GG JHNAUR SIOHG HUW REL GC "
    "ZSRE GUWF UPPURF VEWOFFWODL TB OFRSR, AAQ KUQ PS GUOG KV HNER GG KO "
    "VA DESJTVPS?"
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