import btree


try:
    f = open("mydb", "r+b")
except OSError:
    f = open("mydb", "w+b")


db = btree.open(f)


db[b"3"] = b"three"
db[b"1"] = b"one"
db[b"2"] = b"two"


db.flush()

# Prints b'two'
print(db[b"2"])

# Iterate over sorted keys in the database, starting from b"2"
# until the end of the database, returning only values.
# Mind that arguments passed to values() method are *key* values.
# Prints:
#   b'two'
#   b'three'
for word in db.values(b"2"):
    print(word)

del db[b"2"]

# No longer true, prints False
print(b"2" in db)

# Prints:
#  b"1"
#  b"3"
for key in db:
    print(key)

db.close()

# Don't forget to close the underlying stream!
f.close()
