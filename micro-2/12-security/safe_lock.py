# Safe with a PIN typed in the REPL; locks for 30 s after 3 wrong tries
import hashlib
import ubinascii
import time

PIN_HASH = b"0a4e3e70597a358b9447fa8a647aadf5b76dde95c8e4ab02e5f8cee6caa1cd28"   # sha256 of the PIN; only the hash is stored
MAX_TRIES = 3
tries = 0

while True:
    pin = input("PIN: ").strip().encode()
    if ubinascii.hexlify(hashlib.sha256(pin).digest()) == PIN_HASH:
        print("Open!")
        tries = 0
        break
    tries += 1
    print("Wrong PIN (%d/%d)" % (tries, MAX_TRIES))
    if tries >= MAX_TRIES:
        print("Locked for 30 seconds")
        time.sleep(30)
        tries = 0
