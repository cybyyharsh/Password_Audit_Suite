# dictionary/generator.py
# Password Dictionary Generator for Security Auditing

names = ["rahul", "amit", "admin", "user"]
years = ["1998", "1999", "2000", "2001"]
symbols = ["", "@", "#", "123"]

leet_map = {
    "a": "@",
    "i": "1",
    "e": "3",
    "o": "0"
}

def leet(word):
    result = word
    for k, v in leet_map.items():
        result = result.replace(k, v)
    return result

output = open("custom_wordlist.txt", "w")

for name in names:
    for year in years:
        for sym in symbols:
            base = name + year + sym
            output.write(base + "\n")
            output.write(base.capitalize() + "\n")
            output.write(leet(base) + "\n")

output.close()

print("[+] Dictionary generated successfully.")
print("[+] File: custom_wordlist.txt")
