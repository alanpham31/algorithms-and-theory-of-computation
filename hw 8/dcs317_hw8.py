import re

# 1. validate email
def isValidEmail(email: str) -> bool:
    '''
    validates email address using regex

    needs:
    - username: at least one character (letters, numbers, dots, underscores, dashes)
    - @ symbol
    - domain: at least one character (letter, number, dashes)
    - dot followed by 2-4 letter domain

    args:
        email: string of email address

    return:
        boolean of whether email is valid
    '''

    pattern = r"^[A-Za-z0-9._-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,4}$"
    return re.fullmatch(pattern, email) is not None

# 2. strong pass
def isStrong(pw: str) -> bool:
    '''
    checks if pass meets strong pass requirements
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character from !@#$%^&*

    args:
        password: string

    return:
        boolean whether pass is strong or not
    '''

    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"[a-z]", pw):
        return False
    if not re.search(r"\d", pw):
        return False
    if not re.search(r"[!@#$%^&*]", pw):
        return False
    return True

def normalizePhone(phone):
    '''
    normalize US phone # to format (xxx) xxx-xxxx
    
    accepts:
    - (xxx)xxx-xxxx
    - (xxx) xxx-xxxx
    - xxx-xxx-xxxx
    - xxx.xxx.xxxx
    - xxxxxxx

    args:
        phone: string

    return:
        normalized phone string or non if invalid
    '''
    pattern = r"^\(?(\d{3})\)?[ .-]?(\d{3})[ .-]?(\d{4})$"
    match = re.match(pattern, phone)

    if match:
        # extract 3 groups (area code, prefix, and line number)
        area_code = match.group(1)
        prefix = match.group(2)
        line_number = match.group(3)

        # return normalized format 
        return f"({area_code}) {prefix}-{line_number}"
    return None

def main():
    print("testing isValidEmail function: \n")
    
    # good email tests
    email_tests_good = [
        "user@example.com",
        "john.doe123@test-domain.edu",
        "valid_email-2024@company.info",
        "isThisEmail@stillvalid.com",
        "butlerWillaim@bates.edu"
    ]
    
    # bad email tests
    email_tests_bad = [
        "@example.com",  # no username
        "user@.com",  # no domain
        "user@domain.toolong",  # domain too long
        "hello@world.com@", # @ at the end
        "why.world@hello" # wrong order and domain too long
    ]
    
    print("\ngood emails: ")
    for email in email_tests_good:
        result = isValidEmail(email)
        print(f"  {email:40} -> {result}")
    
    print("\nbad emails: ")
    for email in email_tests_bad:
        result = isValidEmail(email)
        print(f"  {email:40} -> {result}")
    
    print("\ntesting isStrong function: \n")
    
    # strong password tests
    password_tests_strong = [
        "Passw0rd!",
        "Str0ng@Pass",
        "MyP@ssw0rd123",
        "ILoveComputerScience15#13",
        "D0nth@ckm3"
    ]
    
    # Weak password tests
    password_tests_weak = [
        "short1!",  # too short
        "nouppercase1!",  # no uppercase
        "NOLOWERCASE1!",  # no lowercase
        "whyHelloThere1", # no special char
        "thisissuchAGreatPass" # no numbers
    ]
    
    print("\nstrong passwords:")
    for pwd in password_tests_strong:
        result = isStrong(pwd)
        print(f"  {pwd:40} -> {result}")
    
    print("\nweak passwords:")
    for pwd in password_tests_weak:
        result = isStrong(pwd)
        print(f"  {pwd:40} -> {result}")
    
    print("\ntesting normalizePhone function: \n")

    
    # good phone number tests
    phone_tests_good = [
        "(555)123-4567",
        "(555) 123-4567",
        "555-123-4567",
        "555.123.4567",
        "5551234567"
    ]
    
    # bad phone number tests
    phone_tests_bad = [
        "123-4567",  # Missing area code
        "(555)12-4567",  # Wrong format
        "555-1234-567",  # Wrong grouping
        "abcd-efg-hijk",  # Not numbers
        "(555) 123 4567"  # Wrong separator
    ]
    
    print("\ngood phone numbers:")
    for phone in phone_tests_good:
        result = normalizePhone(phone)
        print(f"  {phone:20} -> {result}")
    
    print("\nbad phone numbers:")
    for phone in phone_tests_bad:
        result = normalizePhone(phone)
        print(f"  {phone:20} -> {result}")


if __name__ == "__main__":
    main()