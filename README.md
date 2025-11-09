# Salted Hashes

## Prior files to have

1. hashes.csv - The given data
2. hashes.raw - Extracted hashes(one hash per line)

## Steps

1. Run

    ``` bash

        python3 test_salts.py

    ```

2. On the terminal after noting the salt run

    ``` bash

        SALT="www.exploringsecurity.com"
        rm -f hashes.txt
        while read -r h; do
        echo "${h}:${SALT}"
        done < hashes.raw > hashes.txt

    ```

3. Run

    ``` bash

        hashcat -m 120 -a 0 hashes.txt rockyou.txt --status --status-timer=10

    ```

4. Run

    ``` bash

        hashcat -m 120 -a 6 hashes.txt rockyou.txt ?d?d --status

    ```

5. Run

    ``` bash

        hashcat -m 120 -a 0 hashes.txt ~/SecLists/Passwords/Common-Credentials/Pwdb_top-1000000.txt -r ~/SecLists/password_cracking_rules/OneRuleToRuleThemAll.rule -O -w 3

    ```

6. Run

    ``` bash

        hashcat --show -m 120 hashes.txt > hashcat_show.txt

    ```

7. Run

    ``` bash

        python3 map.py

    ```
