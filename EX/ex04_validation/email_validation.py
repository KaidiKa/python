"""Email validation."""


def has_at_symbol(email: str) -> bool:
    """
    Check if email has @ symbol in it.

    :param email: email to be checked
    :return: True if the email has @ symbol in it. False otherwise.
    """
    if "@" in email:
        return True
    else:
        return False


def is_valid_username(email: str) -> bool:
    """
    Check if email has no special symbols in it.

    :param email: email to be checked
    :return: True if the username has no special symbols in it. False otherwise.
    """
    if email.count("@") > 1:
        return False
    char_index = email.find("@")
    username = email[0:char_index]
    for char in username:
        if char.isalpha() or char.isdigit() or char == ".":
            continue
        else:
            return False
    return True


def find_domain(email: str) -> str:
    """
    Check if email has an email domain name.

    :param email: email to be checked
    :return: return email domain
    """
    char_index = email.find("@")
    domain = email[char_index + 1:len(email)]
    if email.count("@") > 1:
        new_email = email.replace("@", "", 1)
        char_index = new_email.find("@")
        domain = new_email[char_index + 1:len(new_email)]
        return domain

    return domain


def is_valid_domain(email: str) -> bool:
    """
    Check if email has a valid email domain name.

    It has to contain exactly one dot and use only alphabetic characters.
    Between @ and dot can be 3-10 characters.
    After the dot it can have 2-5 characters
    :param email: email to be checked
    :return: True if the email has a valid email domain name in it. False otherwise.
    """
    domain = find_domain(email)
    if domain.count(".") > 1 or domain.count(".") < 1:
        return False
    for char in domain[0:]:
        if not char.isalpha():
            if char == ".":
                continue
            return False
    dot_index = domain.find(".")
    if 3 <= dot_index <= 10:
        top_level_domain = domain[dot_index + 1:]
        print(len(top_level_domain))
        if 2 <= len(top_level_domain) <= 5:
            return True
    return False


def is_valid_email_address(email: str) -> bool:
    """
    Check if email is valid and all requierments have been met.

    :param email: email to be checked
    :return: True if the email is valid. False otherwise.
    """
    if has_at_symbol(email) and is_valid_username(email) and is_valid_domain(email):
        return True
    else:
        return False


def create_email_address(domain: str, username: str) -> str:
    """
    Check if email is valid and all requierments have been met and then return new email.

    Otherwise, return error statement "Cannot create a valid email address using the given parameters!"
    :param domain: email to be checked
    :param username: username to be checked
    :return: If requierments are met then return new email adress. If False then return error statement.
    """
    email = username + "@" + domain
    if is_valid_email_address(email):
        return email
    else:
        return "Cannot create a valid email address using the given parameters!"


if __name__ == '__main__':
    print("Email has the @ symbol:")
    print(has_at_symbol("joonas.kivi@gmail.com"))  # -> True
    print(has_at_symbol("joonas.kivigmail.com"))  # -> False

    print("\nUsername has no special symbols:")
    print(is_valid_username("martalumi@taltech.ee"))  # -> True
    print(is_valid_username("marta.lumi@taltech.ee"))  # -> True
    print(is_valid_username("marta lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta&lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta@lumi@taltech.ee"))  # -> False

    print("\nFind the email domain name:")
    print(find_domain("karla.karu@saku.ee"))  # -> saku.ee
    print(find_domain("karla.karu@taltech.ee"))  # -> taltech.ee
    print(find_domain("karla.karu@yahoo.com"))  # -> yahoo.com
    print(find_domain("karla@karu@yahoo.com"))  # -> yahoo.com
    print(find_domain("bemmi@äss66@autod.ee"))

    print("\nCheck if the domain is correct:")
    print(is_valid_domain("pihkva.pihvid@ttu.ee"))  # -> True
    print(is_valid_domain("metsatoll@&gmail.com"))  # -> False
    print(is_valid_domain("ewewewew@i.u.i.u.ewww"))  # -> False
    print(is_valid_domain("pannkook@m.oos"))  # -> False
    print(is_valid_domain("wgfwgvowrb@okj.ee"))
    print(is_valid_domain("wgfwgvowrb@okj.rfdcv"))

    print("\nIs the email valid:")
    print(is_valid_email_address("DARJA.darja@gmail.com"))  # -> True
    print(is_valid_email_address("DARJA=darjamail.com"))  # -> False

    print("\nCreate your own email address:")
    print(create_email_address("hot.ee", "vana.ema"))  # -> vana.ema@hot.ee
    print(create_email_address("jaani.org", "lennakuurma"))  # -> lennakuurma@jaani.org
    print(create_email_address("koobas.com", "karu&pojad"))  # -> Cannot create a valid email address using the given parameters!
