"""Password validator checking."""
from password import is_correct_length
from password import includes_uppercase
from password import includes_lowercase
from password import includes_special
from password import includes_number
from password import is_different_from_old_password


def test_password_lenght_in_range():
    """Test password in range."""
    assert is_correct_length("KuiArnoKoolimajjaJõudisOlidTunnidJubaAlanud") is True
    assert is_correct_length("Kalamaja") is True


def test_password_lenght_out_of_range():
    """Test password out of range(less than 8 and more than 64)."""
    assert is_correct_length("Miisu6") is False
    assert is_correct_length("") is False
    assert is_correct_length("PiimašokolaadKalevkasutamevaidkesktlikultkasvatatudjakorjatudkakaod") is False


def test_password_lenght_border_cases():
    """Test password with 8 and 64 chars."""
    assert is_correct_length("Kaheksas") is True
    assert is_correct_length("JwöojöowajsopölfneöafhipQegNEFqeqFHeqQqeJÖEAFHOÖHFEÖDKFJHÖOHFEFH") is True


def test_password_lenght_outer_cases():
    """Test password with 7 and 65 chars."""
    assert is_correct_length("Seitsme") is False
    assert is_correct_length("JwöojöowajsopölfneöafhipQegNEFqeqFHeqQqeJÖEAFHOÖHFEÖDKFJHÖOHFEFHj") is False


def test_password_has_uppercase():
    """Test if password has at least 1 uppercase char."""
    assert includes_uppercase("Parool") is True
    assert includes_uppercase("parool") is False
    assert includes_uppercase("siniNe88") is True
    assert includes_uppercase("kOllanE") is True
    assert includes_uppercase("SIIRUVIIRU") is True
    assert includes_uppercase("SiIrUvIiRu") is True
    assert includes_uppercase("") is False
    assert includes_uppercase("ABCDEFGHIJKLMNOPQRSZTUVWXY") is True


def test_password_has_lowercase():
    """Test if password has at least 1 lowercase char."""
    assert includes_lowercase("Parool") is True
    assert includes_lowercase("parool") is True
    assert includes_lowercase("rongijaamaootesaal") is True
    assert includes_lowercase("SININE") is False
    assert includes_lowercase("KOLlANE707") is True
    assert includes_lowercase("") is False
    assert includes_lowercase("abcdefghijklmnopqrsztuvwxy") is True


def test_password_has_special_char():
    """Test if password has at least 1 special char."""
    assert includes_special("Parool") is False
    assert includes_special("Paju56kala") is False
    assert includes_special("M:aia-Liis?a") is True
    assert includes_special("SinineViiul+") is True
    assert includes_special("") is False
    assert includes_special(" ") is True
    assert includes_special("!#€%&/-()=?`") is True


def test_password_includes_number():
    """Test if password has at least 1 number."""
    assert includes_number("Banaani8Keeks") is True
    assert includes_number("Korstnapyhkija") is False
    assert includes_number("89o483e3") is True
    assert includes_number("79469368") is True
    assert includes_number("parool?") is False
    assert includes_number("") is False
    assert includes_number("1234567890") is True


def test_is_password_different_from_old():
    """Test if new password is different enough from new one."""
    assert is_different_from_old_password("Kalasaba", "Koerasaba") is False
    assert is_different_from_old_password("Kummutikummitus", "koolimaja89") is True
    assert is_different_from_old_password("MAJONEESISALAT", "majoneesisalat") is False
    assert is_different_from_old_password("Kuulilennuteetunneliluuk", "kuulilennuteetunneliluuk") is False
    assert is_different_from_old_password("lyhemparool", "lyhemparaal") is False
    assert is_different_from_old_password("sibulaMoos", "Sibulamoos") is False


def test_is_different_new_pass_odd_length():
    """Test different cases for odd length new password."""
    assert is_different_from_old_password("Edukas56Kala", "Jõuka56Kala") is False
    assert is_different_from_old_password("Kardinapuu", "uupuluõJ") is True
    assert is_different_from_old_password("pahkluu1990", "pahk1990luu") is True
    assert is_different_from_old_password("majakajahajad", "dajalajakajam") is False
    assert is_different_from_old_password("Korstna99pühikjad", "dajikhüp99antsroK") is False
    assert is_different_from_old_password("Kardinapuu", "Jõulupuud") is True
    assert is_different_from_old_password("Eduardkaja77", "77ajakdraudE") is False


def test_is_different_new_pass_even_length():
    """Test different cases for even length new passwords."""
    assert is_different_from_old_password("Edukas56Kala", "Jõuka56Kalad") is False
    assert is_different_from_old_password("Kardinapuud", "duupuluõJ") is True
    assert is_different_from_old_password("pahkluud1990", "pahk1990luud") is True
    assert is_different_from_old_password("Kardinapuu", "Jõulupuu") is True
    assert is_different_from_old_password("Eduardkaja77", "7ajakdraudE") is False
    assert is_different_from_old_password("majakajahaja", "ajalajakajam") is False
    assert is_different_from_old_password("Korstna99pühikja", "ajikhüp99antsroK") is False
