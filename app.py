# The run commands are: 
# python -m pip install streamlit (if needed)
# python -m streamlit run app.py
import streamlit as st

# cryptography methods:

def encode(plain_text: str, cipher_key: str) -> str:
    # edge cases:
    if not plain_text:
        return ""
    if not cipher_key:
        return plain_text
    
    res = ""
    plain_text = plain_text.upper()
    cipher_key = "".join(c for c in cipher_key.upper() if c.isalpha())
    if not cipher_key:
        return plain_text

    cipher_keylen = len(cipher_key)
    k = 0 # advances only on letters, ignores spaces

    for char in plain_text:
        if not char.isalpha():
            res += char # keep spaces and punctuation
            continue
        shift = ord(cipher_key[k % cipher_keylen]) - ord('A')
        res += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        k += 1
    return res

def decode(cipher_text: str, cipher_key: str) -> str:
    #edge cases
    if not cipher_text:
        return ""
    cipher_text = cipher_text.upper()
    cipher_key = "".join(c for c in cipher_key.upper() if c.isalpha())
    if not cipher_key:
        return cipher_text
    cipher_keylen = len(cipher_key)
    res = ""
    k = 0
    for char in cipher_text:
        if not char.isalpha():
            res += char
            continue
        shift = ord(cipher_key[k % cipher_keylen]) - ord('A')
        res += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
        k += 1
    return res

# convert every input to uppercase
def to_uppercase():
    for key in st.session_state.keys():
        st.session_state[key] = st.session_state[key].upper().strip()

st.title("Multialphabetic Vigenere Cipher")

st.header("Encode a string below:")

encode_plain_text = st.text_input("Provide string to encode:", key="in1", on_change=to_uppercase)
encode_key = st.text_input("Pick the key:", key="in2", on_change=to_uppercase)

if encode_plain_text:
    st.write(f"The encoded result is: **{encode(encode_plain_text, encode_key)}**")
else:
    st.write("Empty string.")

    
st.header("Decode a string below:")

decode_plain_text = st.text_input("Provide string to decode:", key="in3", on_change=to_uppercase)
decode_key = st.text_input("Pick the key:", key="in4", on_change=to_uppercase)

if decode_plain_text:
    st.write(f"The decoded result is: **{decode(decode_plain_text, decode_key)}**")
else:
    st.write("Empty string.")