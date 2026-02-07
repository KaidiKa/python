"""Entry."""
import re


def parse(row: str) -> tuple:
    """
    Parse string row into a tuple.

    The row has a first name, last name, ID code, phone number, date of birth and address.
    Only ID code is mandatory, other values may not be included.

    They can be found by the following rules:
    - Both the first name and last name begin with a capital letter and are followed by a lowercase letter
    - ID code is an 11-digit number
    - Phone number has the same rules applied as in the previous task
    - Date of birth is in the form of dd-MM-YYYY
    - Address is everything else that's left

    :param row: given string to find values from
    :return: tuple of values found in given string
    """
    first_name = None
    last_name = None
    id_code = None
    phone = None
    birthday = None

    pattern = r'\d{11}'
    id_result = re.search(pattern, row)
    if id_result:
        id_code = id_result.group(0)
        row = row.replace(id_code, '', 1)

    pattern = r'([A-Z][a-z]+)([A-Z][a-z]+)'
    name_result = re.match(pattern, row)
    if name_result:
        first_name, last_name = name_result.groups()
        row = row.replace(first_name, '', 1).replace(last_name, '', 1)

    pattern = r'[+]?[0-9]{3}[ ]?\d{8}'
    phone_result = re.search(pattern, row)
    if not phone_result:
        pattern = r'\d{8}'
        phone_result = re.search(pattern, row)
    if phone_result:
        phone = phone_result.group(0)
        row = row.replace(phone, '', 1)

    pattern = r'\d{2}-\d{2}-\d{4}'
    birthday_result = re.search(pattern, row)
    if birthday_result:
        birthday = birthday_result.group(0)
        row = row.replace(birthday, '', 1)

    address = row.strip()
    if address == '':
        address = None

    return first_name, last_name, id_code, phone, birthday, address


if __name__ == '__main__':
    print(parse('PriitPann39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are'))
    # (None, None, '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('PriitPann3971204762302-12-1998Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', None, '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('PriitPann39712047623+372 56887364Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', None, 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('39712047623'))
    # (None, None, '39712047623', None, None, None)
    print(parse('HeinoPlekk697120476235688736412-09-2020Tartu mnt 183,Tallinn,16881,Eesti'))
    print(parse('PriitTagumik59712047623+3725688736412-12-1978Oja 18-2,Pärnumaa,Are'))
