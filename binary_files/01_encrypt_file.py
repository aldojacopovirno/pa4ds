# Assignment
# Create a simple file encryption program that works on a file in binary mode.
# For each byte, add 128 if it is smaller than 128, otherwise subtract 128, and
# overwrite the byte with the new value. Work on a copy of lighthouse_log.txt,
# named lighthouse_log_copy.tmp: create the copy only if it does not exist yet.
# Display the content of the copy after processing it. The first run should
# produce a mess; running the program again should restore the original text.
#
# Solution

from pathlib import Path
from shutil import copyfile

FOLDER = Path(__file__).parent
SOURCE_FILENAME = FOLDER / 'lighthouse_log.txt'
COPY_FILENAME = FOLDER / 'lighthouse_log_copy.tmp'
BYTE_MIDPOINT = 128

# The program overwrites its file, so it never touches the original. An existing
# copy is kept: copying again would erase the encryption we want to reverse.
if not COPY_FILENAME.exists():
    copyfile(SOURCE_FILENAME, COPY_FILENAME)

# Mode "r+b" opens a binary file for both reading and writing, without emptying it.
with open(COPY_FILENAME, 'r+b') as file:
    while True:
        # Remember where the next byte starts, so we can write over it.
        position = file.tell()
        byte = file.read(1)

        # An empty bytes object means the end of the file: stop the loop.
        if not byte:
            break

        # Indexing a bytes object gives an integer between 0 and 255.
        value = byte[0]

        # Both branches stay in that range, and applying the rule twice undoes it.
        if value < BYTE_MIDPOINT:
            value += BYTE_MIDPOINT
        else:
            value -= BYTE_MIDPOINT

        # Reading moved one byte forward: go back before writing. The write then
        # leaves the position at the start of the following byte.
        file.seek(position)
        file.write(bytes([value]))

    # All bytes are processed: return to the start to read the whole result.
    file.seek(0)
    print(file.read())
