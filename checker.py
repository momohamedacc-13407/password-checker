# password checker

def password_check(password):
    # List of common passwords
    list_passd = ["password", "123456", "qwerty"]
    if password.lower() in list_passd:
        return"Common password"
    # Strong needs 12+ characters, a number and a capital letter
    has_digit = False
    has_upper = False
    len_pass = len(password)
    # Check each character for a number or a capital letter 
    for passd in password:
        if passd.isdigit():
            has_digit = True
        if passd.isupper():
            has_upper = True
    # Decide: Weak, Strong, Medium
    if len_pass < 8 :
        return"Weak"
    elif len_pass >= 12 and has_digit and has_upper:
        return"Strong"
    else:
        return"Medium"

# 3 tries, stop early if the password is Strong 
count = 0     
while count < 3:
    user_pass = input("Enter your Password: ")
    count +=1
    
    result = password_check(user_pass)
    print(result)
    if result == "Strong" :
        break
    
   