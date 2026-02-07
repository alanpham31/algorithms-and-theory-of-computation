import math
import sys

# 1. compress
def compress(msg):
    # initialize dictionary with single ASCII characters
    dct = {chr(i): i for i in range(256)}
    next_code = 256

    output = []
    w = ""

    for c in msg: 
        wc = w + c
        if wc in dct:
            w = wc
        else:
            output.append(dct[w])
            dct[wc] = next_code
            next_code += 1
            w = c
    if w:
        output.append(dct[w])
    return output, dct

# 2. pack and wirte to file
def packAndWrite(symbols, filename):
    # find required bits
    bits_needed = math.ceil(math.log2(max(symbols)))
    bits_needed = math.ceil(bits_needed / 16) * 16
    bytes_needed = bits_needed // 8

    # new output filename
    outname = filename.rsplit(".", 1)[0] + ".lzw"

    with open(outname, "wb") as f:
        # write 1 bytle telling how many bytes per code
        f.write(bytes_needed.to_bytes(1, byteorder="big"))

        packed = 0
        bits_remaining = 64 # pack into 64 bit blocks

        for code in symbols:
            bits_remaining -= bits_needed
            packed = (packed << bits_needed) | code

            # if block is filled, write
            if bits_remaining == 0:
                f.write(packed.to_bytes(8, byteorder = "big"))
                packed = 0
                bits_remaining = 64
        # leftover bits if block not aligned
        if bits_remaining != 64:
            packed = packed << bits_remaining 
            f.write(packed.to_bytes(8, byteorder = "big"))

# 3. read and unpack from file
def readAndUnpack(filename):
    codes = []
    with open(filename, "rb") as f:
        bytes_needed = int.from_bytes(f.read(1), byteorder = "big")
        bits_needed = bytes_needed * 8
        mask = (1 << bits_needed) - 1

        while True:
            block = f.read(8) # read 64 bit block
            if not block:
                break

            packed = int.from_bytes(block, byteorder = "big")
            bits_remaining = 64

            while bits_remaining >= bits_needed:
                bits_remaining -= bits_needed
                code = (packed >> bits_remaining) & mask
                codes.append(code)
    return codes

# decompress
def decompress(symbols):
    dct = {i: chr(1) for i in range(256)}
    next_code = 256

    prev = symbols[0]
    msg = dct[prev]
    out_codes = [prev]

    for code in symbols[1:]:
        if code in dct:
            entry = dct[code]
        else:
            entry = dct[prev] + dct[prev][0] # special case
        
        msg += entry
        dct[next_code] = dct[prev] + entry[0]
        next_code += 1
        prev = code
        out_codes.append(code)

    return msg, dct, out_codes

def main():
    filename = "moby.txt"

    with open(filename, "r", encoding="utf-8") as f:
        msg = f.read()

    symbols, dct = compress(msg)
    packAndWrite(symbols, filename)
    
    lzw_filename = filename.rsplit(".", 1)[0] + ".lzw"
    decoded_symbols = readAndUnpack(lzw_filename)

    decode_msg, decode_dct, decode_symbols = decompress(decoded_symbols)

    print(f"msg matches? {msg == decode_msg}")

    reversed_dct = {v: k for k, v in decode_dct.items()}
    print(f"dct matches? {dct == reversed_dct}")

    print(f"codes match? {symbols == decode_symbols}")

if __name__ == "__main__":
    main()