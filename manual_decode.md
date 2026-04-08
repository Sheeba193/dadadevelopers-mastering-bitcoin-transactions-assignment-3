# Manual Decode of Bitcoin Transaction

## Raw Transaction Hex

`0200000000010131811cd355c357e0e01437d9bcf690df824e9ff785012b6115dfae3d8e8b36c10100000000fdffffff0220a107000000000016001485d78eb795bd9c8a21afefc8b6fdaedf718368094c08100000000000160014840ab165c9c2555d4a31b9208ad806f89d2535e20247304402207bce86d430b58bb6b79e8c1bbecdf67a530eff3bc61581a1399e0b28a741c0ee0220303d5ce926c60bf15577f2e407f28a2ef8fe8453abd4048b716e97dbb1e3a85c01210260828bc77486a55e3bc6032ccbeda915d9494eda17b4a54dbe3b24506d40e4ff43030e00`

---

## 1. Version

Hex:
`02000000`

Little-endian conversion:
`0x00000002`

Decoded Value:
**2**

---

## 2. SegWit Marker and Flag

Hex:
`00 01`

Explanation:

* `00` = Marker
* `01` = Flag

Decoded Meaning:
**Indicates a SegWit transaction**

---

## 3. Input Count

Hex:
`01`

Decoded Value:
**1 Input**

---

## 4. Input Details

### Previous Transaction ID

Hex (little-endian):
`31811cd355c357e0e01437d9bcf690df824e9ff785012b6115dfae3d8e8b36c1`

Reversed to display format:
`c1368b8e3daedf15612b0185f79f4e82df90f6bcd93714e0e057c355d31c8131`

---

### Output Index (Vout)

Hex:
`01000000`

Decoded Value:
**1**

---

### ScriptSig Length

Hex:
`00`

Decoded Meaning:
**Empty ScriptSig (typical for SegWit)**

---

### Sequence

Hex:
`fdffffff`

Little-endian Conversion:
`4294967293`

---

## 5. Output Count

Hex:
`02`

Decoded Value:
**2 Outputs**

---

## 6. Output 1

### Value

Hex:
`20a1070000000000`

Little-endian:
`500000 sats`

BTC:
**0.005 BTC**

---

### ScriptPubKey

Hex:
`001485d78eb795bd9c8a21afefc8b6fdaedf71836809`

Decoded Type:
**P2WPKH**

---

## 7. Output 2

### Value

Hex:
`4c08100000000000`

Little-endian:
`1050700 sats`

BTC:
**0.010507 BTC**

---

### ScriptPubKey

Hex:
`0014840ab165c9c2555d4a31b9208ad806f89d2535e2`

Decoded Type:
**P2WPKH**

---

## 8. Witness Data

### Witness Item Count

Hex:
`02`

Meaning:
**Two witness stack items**

---

### Signature

`304402207bce86d430b58bb6b79e8c1bbecdf67a530eff3bc61581a1399e0b28a741c0ee0220303d5ce926c60bf15577f2e407f28a2ef8fe8453abd4048b716e97dbb1e3a85c01`

---

### Public Key

`0260828bc77486a55e3bc6032ccbeda915d9494eda17b4a54dbe3b24506d40e4ff`

---

## 9. Locktime

Hex:
`43030e00`

Little-endian Conversion:
`918339`

---

## Final Summary

| Field              | Value          |
| ------------------ | -------------- |
| Version            | 2              |
| SegWit             | Yes            |
| Inputs             | 1              |
| Outputs            | 2              |
| Total Output Value | 1,550,700 sats |
| Locktime           | 918339         |

---

## Transaction Reference

Mempool Link: https://mempool.space/tx/04f487fe9754a925c2e96492afeab47e7c839d0582eef80b3ecc9ca3afa05842
