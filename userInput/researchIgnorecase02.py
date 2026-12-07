import re

url = input("URL: ").strip()

if matches := re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))


# := is the walrus operator introduced in Python 3.8. It allows you to assign a value to a variable as part of an expression. In this case, it assigns the result of the regex search to the variable `matches` and checks if it is not None in a single line. If there is a match, it prints the username extracted from the URL.