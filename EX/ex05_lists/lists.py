"""Phone inventory."""


def list_of_phones(all_phones: str) -> list:
    """
    Return list of phones.

    The input string contains of phone brands and models, separated by comma.
    Both the brand and the model do not contain spaces (both are one word).

    "Google Pixel,Honor Magic5,Google Pixel" => ["Google Pixel', 'Honor Magic5', 'Google Pixel"]
    """
    phone_list = all_phones.split(",")
    if phone_list == ['']:
        return []
    return phone_list


def phone_brands(all_phones: str) -> list:
    """
    Return list of unique phone brands.

    The order of the elements should be the same as in the input string (first appearance).

    "Google Pixel,Honor Magic5,Google Pixel" => ["Google", "Honor"]
    """
    phones = list_of_phones(all_phones)
    brand_list = []
    for i in phones:
        space = i.find(" ")
        brand = i[0:space]
        if brand not in brand_list:
            brand_list.append(brand)
        else:
            continue

    if brand_list == ['']:
        return []
    return brand_list


def phone_models(all_phones: str) -> list:
    """
    Return list of unique phone models.

    The order of the elements should be the same as in the input string (first appearance).

    "Honor Magic5,Google Pixel,Honor Magic4" => ['Magic5', 'Pixel', 'Magic4']
    """
    phones = list_of_phones(all_phones)
    model_list = []
    for i in phones:
        space = i.find(" ")
        model = i[space + 1:]
        if model not in model_list:
            model_list.append(model)
        else:
            continue
    if model_list == ['']:
        return []
    return model_list


def search_by_brand(phones: str, brand: str) -> list:
    """
    Return list of phone brands that contain the given brand.

    The order of the elements should be the same.
    :param phones: to be made into a list and then to be checked.
    :param brand: a brand to be searched from phones list.
    :return: result_list if it conatins that brand.
    """
    phones_list = list_of_phones(phones)
    result_list = []
    brand_lower = brand.lower()
    for phone in phones_list:
        phone_lower = phone.lower()
        phone_list = phone_lower.split(" ")
        if brand_lower in phone_list:
            result_list.append(phone)
        else:
            continue
    if result_list == ['']:
        return []
    return result_list


def search_by_model(phones: str, model: str) -> list:
    """
    Return list of phone models that contain the model.

    The order of the elements should be the same as in the input string (first appearance).
    :param phones: to be made into a list and then to be checked
    :param model: a brand to be searched from phones list
    :return: result_list if it conatins that model.
    """
    phones_list = list_of_phones(phones)
    result_list = []
    model_lower = model.lower()
    for phone in phones_list:
        phone_lower = phone.lower()
        phone_list = phone_lower.split(" ")
        if model_lower == phone_list[0]:
            return []
        if model_lower in phone_list:
            result_list.append(phone)
        else:
            continue
    if result_list == ['']:
        return []
    return result_list


print(list_of_phones("Google Pixel,Honor Magic5,Google Pixel"))  # ["Google Pixel', 'Honor Magic5', 'Google Pixel"]
print(phone_brands("Google Pixel,Honor Magic5,Google Pix,Honor Magic6,IPhone 12,Samsung S10,Honor Magic,IPhone 11"))
# ['Google', 'Honor', 'IPhone', 'Samsung']
print(phone_brands("Google Pixel,Google Pixel,Google Pixel,Google Pixel"))  # ['Google']
print(phone_brands(""))  # []
print(phone_models("IPhone 14,Google Pixel,Honor Magic5,IPhone 14"))  # ['14', 'Pixel', 'Magic5']
print(search_by_brand("IPhone 14,iphone 7,IPHONE 11 Pro", "IPhone"))
print(search_by_brand("IPhone 14,iphone 7,IPHONE 11 Pro", "IPHONE"))
print(search_by_model("IPhone X,IPhone 12 Pro,IPhone 14 pro Max", "pro"))
print(search_by_model("IPhone X,IPhone 12 Pro,IPhone 14 pro Max", "iphone"))
print(search_by_model("IPhone X,IPhone 12 Pro,IPhone 14 pro Max", "1"))
print(search_by_model("IPhone X,IPhone 12 Pro,IPhone 14 pro Max", "Ma"))
print(search_by_brand('Google Pixel, GOOGLE Pixel, GooGle Pixel, GooGLE Pixel2, google Pixel 2022, nongoogle pixel, ...', 'Google'))
