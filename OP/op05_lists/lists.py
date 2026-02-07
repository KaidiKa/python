"""Phone inventory."""


def phone_brand_and_models(all_phones: str):
    """
    Create a list of structured information about brands and models.

    For each different phone brand in the input string an element is created in the output list.
    The element itself is a list, where the first position is the name of the brand (string),
    the second element is a list of models for the given brand (list of strings).

    No duplicate brands or models should be in the output.

    The order of the brands and models should be the same as in the input list (first appearance).

    "Honor Magic5,IPhone 11,IPhone 12,Google Pixel,Samsung Galaxy S22,IPhone 13,IPhone 13,Google Pixel2" =>
    [['Honor', ['Magic5']], ['IPhone', ['11', '12', '13']], ['Google', ['Pixel', 'Pixel2']], ['Samsung', ['Galaxy S22']]]
    """
    if all_phones == ['']:
        return []
    phone_list = all_phones.split(',')
    new_phone_list = []
    brands_dict = {}
    # Split into brand and model
    for phone in phone_list:
        if phone == ['']:
            continue
        phones = phone.strip().split(' ', 1)
        if len(phones) == 2:
            brand, model = phones
        else:
            # When no model given
            brand = phone.strip()
            model = ""

        if brand in brands_dict:
            if model not in brands_dict[brand]:
                brands_dict[brand].append(model)
        else:
            brands_dict[brand] = [model]

    for brand, models in brands_dict.items():
        new_phone_list.append([brand, models])

    return new_phone_list


def add_phones(phone_list, all_phones) -> list:
    """
    Add phones from the list into the existing phone list.

    The first parameter is in the same format as the output of the previous function.
    The second parameter is a string of comma separated phones (as in all the previous functions).
    The task is to add phones from the string into the list.

    Hint: This and phone_brand_and_models are very similar functions. Try to use one inside another.

    [['IPhone', ['11']], ['Google', ['Pixel']]] and "IPhone 12,Samsung Galaxy S22,IPhone 11"

        =>

    [['IPhone', ['11', '12']], ['Google', ['Pixel']], ['Samsung', ['Galaxy S22']]]
    """
    if all_phones == ['']:
        return phone_list
    new_phone_list = ''
    if [''] in phone_list:
        for phone in phone_list:
            if phone == '':
                new_phone_list = phone_list.remove([''])
        if phone_list == ['']:
            if all_phones is str:
                return phone_brand_and_models(all_phones)
            else:
                return all_phones

    first_list = phone_list_as_string(new_phone_list)
    new_list = first_list + ',' + all_phones
    result = phone_brand_and_models(new_list)
    return result


def number_of_phones(all_phones: str) -> list:
    """
    Create a list of tuples with brand quantities.

    The result is a list of tuples.
    Each tuple is in the form: (brand_name: str, quantity: int).
    The order of the tuples (brands) is the same as the first appearance in the list.
    """
    phone_list = all_phones.split(',')
    brand_list = []
    for phone in phone_list:
        space = phone.find(" ")
        brand = phone[0:space]

        if brand not in brand_list:
            brand_list.append(brand)
        else:
            continue

    if brand_list == ['']:
        return []

    quantity_list = []
    for brand in brand_list:
        count = all_phones.count(brand)
        quantity = (brand, count)
        quantity_list.append(quantity)
    return quantity_list


def phone_list_as_string(phone_list: list) -> str:
    """
    Create a list of phones.

    The input list is in the same format as the result of phone_brand_and_models function.
    The order of the elements in the string is the same as in the list.
    [['IPhone', ['11']], ['Google', ['Pixel']]] =>
    "IPhone 11,Google Pixel"
    [['IPhone', ['11', '15']], ['Google', ['Pixel']]] =>
    "IPhone 11,IPhone 15,Google Pixel"
    """
    new_phone_list = []
    for phone in phone_list:
        brand = phone[0]
        models = phone[1]

        for model in models:
            new_phone_list.append(f"{brand} {model}")
    corrected_list = ','.join(new_phone_list)
    return corrected_list


print(phone_brand_and_models("Honor Magic5,Google Pixel2,Google Pixel6,IPhone 7,Google Pixel,Google Pixel,IPhone 14"))
# [['Honor', ['Magic5']], ['Google', ['Pixel2', 'Pixel6', 'Pixel']], ['IPhone', ['7', '14']]]

print(phone_brand_and_models("Google Pixel,Google Pixel,Google Pixel,Google Pixel"))  # [['Google', ['Pixel']]]
print(phone_brand_and_models(""))  # []

print(add_phones([['IPhone', ['11']], ['Google', ['Pixel']]], "IPhone 12,Samsung Galaxy S22,IPhone 11"))
# [['IPhone', ['11', '12']], ['Google', ['Pixel']], ['Samsung', ['Galaxy S22']]]
print(number_of_phones("IPhone 11,Google Pixel,Honor Magic5,IPhone 12"))  # [('IPhone', 2), ('Google', 1), ('Honor', 1)]

print(number_of_phones("HTC one,HTC one,HTC one,HTC one"))  # [('HTC', 4)]

print(number_of_phones(""))  # []

print(phone_list_as_string([['IPhone', ['11']], ['Google', ['Pixel']]]))  # "IPhone 11,Google Pixel"
print(phone_list_as_string([['IPhone', ['11', '15']], ['Google', ['Pixel']]]))
print(add_phones(['', ['']], ['Google', ['Pixel2', 'Pixel']]))  # -> [['Google', ['Pixel2', 'Pixel']]]
