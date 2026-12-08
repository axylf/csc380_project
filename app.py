# To run: perform: 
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
    cipher_key = cipher_key.upper()
    cipher_keylen = len(cipher_key)
    for i, char in enumerate(plain_text):
        res += chr(((ord(char) % ord('A')) + (ord(cipher_key[i % cipher_keylen]) % ord('A'))) % 26 + ord('A')) 
        print("Cipher at: ", cipher_key[i % cipher_keylen])
        print("Res: ", res)
    return res

def decode(cipher_text: str, cipher_key: str) -> str:
    # edge cases:
    if not cipher_text:
        return ""
    if not cipher_key:
        return cipher_text
    
    res = ""
    cipher_text = cipher_text.upper()
    cipher_key = cipher_key.upper()
    cipher_keylen = len(cipher_key)
    for i, char in enumerate(cipher_text):
        res += chr(((ord(char) % ord('A')) - (ord(cipher_key[i % cipher_keylen]) % ord('A'))) % 26 + ord('A')) 
        print("Cipher at: ", cipher_key[i % cipher_keylen])
        print("Res: ", res)
    return res



print(encode("BISCUIT", "keyy"))

# convert every input to uppercase
def to_uppercase():
    for key in st.session_state.keys():
        st.session_state[key] = st.session_state[key].upper().strip()

st.title("Multialphabetic Vigenere Cipher")

st.header("Encode a string below:")

encode_plain_text = st.text_input("Provide string to encode:", key="in1", on_change=to_uppercase)
encode_key = st.text_input("Pick the key for the cipher string:", key="in2", on_change=to_uppercase)

if encode_plain_text:
    st.write(f"The encoded result is: **{encode(encode_plain_text, encode_key)}**")
else:
    st.write("Empty string.")

    
st.header("Decode a string below:")

decode_plain_text = st.text_input("Provide string to decode:", key="in3", on_change=to_uppercase)
decode_key = st.text_input("Pick the key for the cipher string:", key="in4", on_change=to_uppercase)

if decode_plain_text:
    st.write(f"The decoded result is: **{decode(decode_plain_text, decode_key)}**")
else:
    st.write("Empty string.")