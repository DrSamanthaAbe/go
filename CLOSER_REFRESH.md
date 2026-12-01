# Closer link page: refreshing the call list

Page: https://go.actuallysleeping.com/closer/ (served from `main`, folder `closer/`).
`closer/data.json` and `closer/products.json` are encrypted. Never commit the plain JSON.

Refresh steps:
1. From Close, list meetings from start of yesterday through 5 days ahead (closer = meeting user, lead, start time).
2. For those leads, get each lead's primary contact email and phone.
3. Write a plain file OUTSIDE the repo, e.g. /tmp/calls.json:
   {"updated":"<ISO time with offset>","calls":[{"t":"<meeting start ISO>","closer":"<closer name>","lead":"<lead name>","email":"<primary email>","phone":"<primary phone or empty>"}]}
4. `python3 closer_encrypt.py /tmp/calls.json <main checkout>/closer/data.json`
5. Commit only `closer/data.json` on `main` and push. Delete /tmp/calls.json.
