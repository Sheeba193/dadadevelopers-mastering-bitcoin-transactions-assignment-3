def read_varint(data, index):
    prefix = data[index]
    index += 1

    if prefix < 0xfd:
        return prefix, index
    elif prefix == 0xfd:
        return int.from_bytes(data[index:index+2], "little"), index + 2
    elif prefix == 0xfe:
        return int.from_bytes(data[index:index+4], "little"), index + 4
    else:
        return int.from_bytes(data[index:index+8], "little"), index + 8


def decode_transaction(tx_hex):
    data = bytes.fromhex(tx_hex)
    index = 0

    # Version
    version = int.from_bytes(data[index:index+4], "little")
    index += 4

    # SegWit Marker/Flag
    segwit = False
    if data[index] == 0 and data[index + 1] == 1:
        segwit = True
        index += 2

    # Inputs
    input_count, index = read_varint(data, index)
    inputs = []

    for _ in range(input_count):
        txid = data[index:index+32][::-1].hex()
        index += 32

        vout = int.from_bytes(data[index:index+4], "little")
        index += 4

        script_len, index = read_varint(data, index)
        script_sig = data[index:index+script_len].hex()
        index += script_len

        sequence = int.from_bytes(data[index:index+4], "little")
        index += 4

        inputs.append({
            "txid": txid,
            "vout": vout,
            "scriptSig": script_sig,
            "sequence": sequence
        })

    # Outputs
    output_count, index = read_varint(data, index)
    outputs = []

    for _ in range(output_count):
        value = int.from_bytes(data[index:index+8], "little")
        index += 8

        script_len, index = read_varint(data, index)
        script_pubkey = data[index:index+script_len].hex()
        index += script_len

        outputs.append({
            "value_sats": value,
            "scriptPubKey": script_pubkey
        })

    # Witness Data
    witness = []
    if segwit:
        for _ in range(input_count):
            item_count, index = read_varint(data, index)
            witness_items = []

            for _ in range(item_count):
                item_len, index = read_varint(data, index)
                item = data[index:index+item_len].hex()
                index += item_len
                witness_items.append(item)

            witness.append(witness_items)

    # Locktime
    locktime = int.from_bytes(data[index:index+4], "little")

    return {
        "version": version,
        "segwit": segwit,
        "inputs": inputs,
        "outputs": outputs,
        "witness": witness,
        "locktime": locktime
    }


# Test Transaction
tx_hex = "0200000000010131811cd355c357e0e01437d9bcf690df824e9ff785012b6115dfae3d8e8b36c10100000000fdffffff0220a107000000000016001485d78eb795bd9c8a21afefc8b6fdaedf718368094c08100000000000160014840ab165c9c2555d4a31b9208ad806f89d2535e20247304402207bce86d430b58bb6b79e8c1bbecdf67a530eff3bc61581a1399e0b28a741c0ee0220303d5ce926c60bf15577f2e407f28a2ef8fe8453abd4048b716e97dbb1e3a85c01210260828bc77486a55e3bc6032ccbeda915d9494eda17b4a54dbe3b24506d40e4ff43030e00"

decoded = decode_transaction(tx_hex)

import json
print(json.dumps(decoded, indent=4))