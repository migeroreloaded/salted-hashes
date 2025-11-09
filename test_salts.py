import hashlib

hashes = {
 "Sparky": "2834da08d58330d8dafbb2ac1c0f85f6b3b135ef",
 "Mark123":"92e54f10103a3c511853c7098c04141f114719c1",
 "superman":"437fbc6892b38db6ac5bdbe2eab3f7bc924527d9",
 "security":"fafa4483874ec051989d53e1e432ba3ac6c9143",
 "Tomtom":"06f6fe0f73c6e197ee43eff4e5f7d10fb9e438b2",
 "JillC":"f44f3b09df53c1c11273def13cacd8922a86d48c"
}

candidate_salts = ["Sparky", "Cross-Out", "Sparky Cross-Out", "www.exploringsecurity.com", "Garda", ""]

candidates = ["12345","123456","password","password1","mark123","Mark123","superman","tomtom","admin"]

def sha1(s): return hashlib.sha1(s.encode()).hexdigest()

for salt in candidate_salts:
    for user, h in hashes.items():
        for pwd in candidates:
            if sha1(salt + pwd) == h:
                print(f"FOUND: {user} -> {pwd}  (salt + pass; salt='{salt}')")
            if sha1(pwd + salt) == h:
                print(f"FOUND: {user} -> {pwd}  (pass + salt; salt='{salt}')")
