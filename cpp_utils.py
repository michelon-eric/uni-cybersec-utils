#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
===============================================================================
File Name   : cpp_utils.py
Author      : clumsycatgirl
Description :
    This file contains utilities for:
    - Encoding/Decoding:
        - ASCII
        - UTF-8
        - UTF-16
        - Binary
        - Hex
        - Base32
        - Base64
    - Hashing:
        - MD5
        - SHA256
        - SHA512
    - Encryption/Decryption:
        - Rotation
        - XOR
        - Caesar
        - Vigenere
    - ANSI Color Constants for pwetty terminal output
===============================================================================
"""

import base64
import hashlib

# -------------------------
# Encoding / Decoding Utils
# -------------------------


def str_to_ascii(text: str) -> bytes:
    return text.encode("ascii")


def ascii_to_str(data: bytes) -> str:
    return data.decode("ascii")


def str_to_utf8(text: str) -> bytes:
    return text.encode("utf-8")


def utf8_to_str(data: bytes) -> str:
    return data.decode("utf-8")


def str_to_utf16(text: str) -> bytes:
    return text.encode("utf-16")


def utf16_to_str(data: bytes) -> str:
    return data.decode("utf-16")


def str_to_binary(text: str) -> bytes:
    return text.encode("utf-8")


def binary_to_str(data: bytes) -> str:
    return data.decode("utf-8")


def str_to_binstr(text: str) -> str:
    return "".join(f"{b:08b}" for b in text.encode("utf-8"))


def binstr_to_str(bstr: str) -> str:
    bytes_list = [int(bstr[i : i + 8], 2) for i in range(0, len(bstr), 8)]
    return bytes(bytes_list).decode("utf-8")


def str_to_hex(text: str) -> str:
    return text.encode("utf-8").hex()


def hex_to_str(h: str) -> str:
    return bytes.fromhex(h).decode("utf-8")


def str_to_b32(text: str) -> str:
    return base64.b32encode(text.encode("utf-8")).decode("utf-8")


def b32_to_str(b32: str) -> str:
    return base64.b32decode(b32.encode("utf-8")).decode("utf-8")


def str_to_b64(text: str) -> str:
    return base64.b64encode(text.encode("utf-8")).decode("utf-8")


def b64_to_str(b64: str) -> str:
    return base64.b64decode(b64.encode("utf-8")).decode("utf-8")


# -------------------------
# Hashing
# -------------------------


def md5(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha512(text: str) -> str:
    return hashlib.sha512(text.encode("utf-8")).hexdigest()


# -------------------------
# Rotation Cipher
# -------------------------


def rotation_encrypt(text: str, shift: int) -> str:
    return "".join(chr((ord(c) + shift) % 256) for c in text)


def rotation_decrypt(text: str, shift: int) -> str:
    return rotation_encrypt(text=text, shift=-shift)


# -------------------------
# XOR Cipher
# -------------------------


def xor_encrypt(text: str, key: str) -> str:
    key_bytes = key.encode("utf-8")
    text_bytes = text.encode("utf-8")
    return "".join(
        chr(b ^ key_bytes[i % len(key_bytes)]) for i, b in enumerate(text_bytes)
    )


def xor_decrypt(cipher: str, key: str) -> str:
    return xor_encrypt(cipher, key)


# -------------------------
# Caesar Cipher
# -------------------------


def caesar_encrypt(text: str, shift: int) -> str:
    result = ""
    for c in text:
        if c.isupper():
            result += chr((ord(c) - ord("A") + shift) % 26 + ord("A"))
        elif c.islower():
            result += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += c
    return result


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


# -------------------------
# Vigenere Cipher
# -------------------------


def vigenere_encrypt(text: str, key: str) -> str:
    result = ""
    key = key.upper()
    key_len = len(key)
    key_index = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[key_index % key_len]) - ord("A")
            if c.isupper():
                result += chr((ord(c) - ord("A") + shift) % 26 + ord("A"))
            else:
                result += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
            key_index += 1
        else:
            result += c
    return result


def vigenere_decrypt(text: str, key: str) -> str:
    result = ""
    key = key.upper()
    key_len = len(key)
    key_index = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[key_index % key_len]) - ord("A")
            if c.isupper():
                result += chr((ord(c) - ord("A") - shift) % 26 + ord("A"))
            else:
                result += chr((ord(c) - ord("a") - shift) % 26 + ord("a"))
            key_index += 1
        else:
            result += c
    return result


# -------------------------
# Colours
# -------------------------

BLACK = "\033[0;30m"
RED = "\033[0;31m"
GREEN = "\033[0;32m"
YELLOW = "\033[0;33m"
BLUE = "\033[0;34m"
MAGENTA = "\033[0;35m"
CYAN = "\033[0;36m"
WHITE = "\033[0;37m"

BBLACK = "\033[1;30m"
BRED = "\033[1;31m"
BGREEN = "\033[1;32m"
BYELLOW = "\033[1;33m"
BBLUE = "\033[1;34m"
BMAGENTA = "\033[1;35m"
BCYAN = "\033[1;36m"
BWHITE = "\033[1;37m"

BG_BLACK = "\033[40m"
BG_RED = "\033[41m"
BG_GREEN = "\033[42m"
BG_YELLOW = "\033[43m"
BG_BLUE = "\033[44m"
BG_MAGENTA = "\033[45m"
BG_CYAN = "\033[46m"
BG_WHITE = "\033[47m"

RESET = "\033[0m"

