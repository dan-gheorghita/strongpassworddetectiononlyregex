#Strong password

import re

test_list = [
    'password',   #test invalid pass
    'pasword',   #test invalid pass
    'Passw0rd',   #test valid pass
    'PASSW0RD',   #test invalid
    'passw0rd',   #test invalid
    'pAssw0rd',   #test valid
]

#Get string out after applying regex
def regex_apply(pattern,string_value):
    regex_pattern = re.compile(pattern)
    find_pattern = regex_pattern.search(string_value)
    if(find_pattern is not None):
        return find_pattern.group()
        
def valid_strongpassword():
    for password in test_list:
        eight_char = regex_apply(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$',password)
        if(eight_char is not None):
            print(eight_char)

valid_strongpassword()
