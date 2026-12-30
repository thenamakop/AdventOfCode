# A message written in hex holds packets nested inside packets. Each starts with a
# version and a type. Type 4 is a plain number, anything else holds more packets,
# told apart either by their total length in bits or by how many there are.
# Turn the hex into a string of bits and read it front to back, calling the
# reader again for each packet found inside. Part 1 adds up all the versions.
# Part 2 works out the message as a sum: the type says whether to add, multiply,
# take the smallest or largest, or compare the two packets inside (1 or 0).

from math import prod

def read(bits, at):
    version = int(bits[at:at + 3], 2)
    kind = int(bits[at + 3:at + 6], 2)
    at += 6
    # a plain number, sent 4 bits at a time; a leading 0 marks the last chunk
    if kind == 4:
        value = ""
        more = "1"
        while more == "1":
            more = bits[at]
            value += bits[at + 1:at + 5]
            at += 5
        return (version, kind, int(value, 2)), at

    inside = []
    # 0 means we are told how many bits follow, 1 means how many packets
    if bits[at] == "0":
        end = at + 16 + int(bits[at + 1:at + 16], 2)
        at += 16
        while at < end:
            packet, at = read(bits, at)
            inside.append(packet)
    else:
        count = int(bits[at + 1:at + 12], 2)
        at += 12
        for _ in range(count):
            packet, at = read(bits, at)
            inside.append(packet)
    return (version, kind, inside), at

def parse(text):
    # each hex character is 4 bits
    bits = "".join(format(int(c, 16), "04b") for c in text)
    return read(bits, 0)[0]

def versions(packet):
    version, kind, body = packet
    if kind == 4:
        return version
    return version + sum(versions(p) for p in body)

def value(packet):
    version, kind, body = packet
    if kind == 4:
        return body
    numbers = [value(p) for p in body]
    if kind == 0:
        return sum(numbers)
    if kind == 1:
        return prod(numbers)
    if kind == 2:
        return min(numbers)
    if kind == 3:
        return max(numbers)
    a, b = numbers
    if kind == 5:
        return int(a > b)
    if kind == 6:
        return int(a < b)
    return int(a == b)

assert parse("D2FE28") == (6, 4, 2021)
assert versions(parse("8A004A801A8002F478")) == 16
assert versions(parse("620080001611562C8802118E34")) == 12
assert versions(parse("C0015000016115A2E0802F182340")) == 23
assert versions(parse("A0016C880162017C3686B18A3D4780")) == 31
assert value(parse("C200B40A82")) == 3
assert value(parse("04005AC33890")) == 54
assert value(parse("880086C3E88112")) == 7
assert value(parse("CE00C43D881120")) == 9
assert value(parse("D8005AC2A8F0")) == 1
assert value(parse("F600BC2D8F")) == 0
assert value(parse("9C005AC2F8F0")) == 0
assert value(parse("9C0141080250320F1802104A08")) == 1

with open("input.txt") as f:
    message = parse(f.read().strip())

print("Part 1:", versions(message))
print("Part 2:", value(message))
