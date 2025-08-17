import struct

# Pack data
data = (123, 456, 78.9)
packed_data = struct.pack('ii f', *data)
print(f"Packed data: {packed_data}")

# Unpack data
unpacked_data = struct.unpack('iif', packed_data)
print(f"Unpacked data: {unpacked_data}")
