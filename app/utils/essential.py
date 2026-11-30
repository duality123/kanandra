
import datetime
import math
import bcrypt
import dropbox
import random
import os

import barcode
from barcode.writer import ImageWriter


# =========================================================
# SECURITY / CONFIG
# =========================================================

pass_phrase = None

# Jangan hardcode private key/token di source code.
# Ambil dari environment variable jika memang diperlukan.
secret_key= '''
-----BEGIN RSA PRIVATE KEY-----
MIIEowIBAAKCAQEA29Np5JxV+JdzqaC189V/La45ot8oydCBIp1S7lOUbMB/hjfb
3LgLCLu4LiuOVFOgnU+dI9aB+3AdEkkWXU5ZKZRnYwOFmMog6uz+Qaaskvz+9UM+
Js9FlJC5EFUcS2URkGo7QK0nW8OpFPNaR59NWfwJRR8khpalt818dbJNNSRSkppj
pTdFIMR5YmUjQtJgSJ+vQl9AjNjFkcgIl+rqXDYmp6vjEyA1vyrFpsaysU6uBetK
ohQRMXUdZoweMwLBgaBV+I0Gr5UtQNBUT//7R2yZWaxRZFmRjYrtAAdWE9VN7WLV
qlfCJgqHa1prjdlxagYj6PFgyut4qIQgYFWM3wIDAQABAoIBADivSgGY7LRXPYyS
tAil148se5FLsUVlPj9ySRXKuJ3Yf6nZEplWXgYI/gPt2FxXWjXmdzNsF4WCUgTK
kvlJgEVwDr7iBBuzl4xsw12jgKHAmnAdQFQao6sdLJORFuQ8MizGr/PMErefeyS7
Yd7RLc2T58IKt0z7YM1GMB9bdHxMoKAG96hH8xDYMHrwQVYl6AafAuFW6rZsV6pN
Hlnnd182javjc/dlkcBquGZtsOJv4z90VJ4g8WTi2XfPG/SiNkph7nwLDvMVwEud
Jn9iUqxVcQk9snERijJL1TVa48/tqxkY2rQa9qirVDzZ+w0VnBtG8PkLT1wIk0AZ
2MCrC+ECgYEA6WNAbC8YN9NZGnLOCkxAPG0COVnDIjfgjLb2bz5tBKSC7H6ytXoq
Bcf1eM7tPeakyBhWqaqUOTjpdcHjpRFncfN5n8YPFTyZpOMb8lvKWNGfEc+J8pp7
GpSR5BdM0CK97Q3s2E2pmYTwh9ynGf7L9K49Es4TlXzP3oJWM+O5BuECgYEA8R/I
+o40ohXX/rQyi8Yw2sQ7pcHNgkxo8oioP8yyrXvs/VzoXZjwO1egx9pyLWsLAQfo
Qwo228DD+J3PUyKt/1fbJ1Ng4ZBcGvtNNJGiWJgkebyVF/8Ecf3AbNzhjtv9a9gI
BegFJt69kHTckbA/d2csZgT3EhiJXOyfJRx1y78CgYEAt0OupMTeWYfmYfRggomZ
r1lR88LejZIfC5/oJzZ32Ltt61MZ9ZM2SE/aG8ExXfgs0Mr70kMWHVDpUgSsQ0RF
XJ95k9KsqVpqs6V6nnchj1kbdZrokc5oeFjNrrP1J0MArJLQtpFVai2Pyr+jn7AK
a9oeLxQPIMVfXTQviJN7CUECgYAc5YBCdrRcEF4YSiQcmB3WudmkHbuxN9MD7dir
/K4VGFroai/2t5NiqTe9e7JfOwrQjtAI6Lp2T32s18y229saVL8Q0W802QYQvbkc
6a8ZCvKkHDOJ8qfnuU9MPJRTeI3AVN1xR8MGS39QRpEAbKzOdHDfsQyjAInFtx3D
Zsu/JQKBgHGgJ2FIFCz1MVI4WqikD/sNaE2GhTZ0R/y9T7qOxTCLH1gDSOnuzdP6
eA5FUbwe083Je7m4YmMiG4s2IUyKiFQbYK4BE9vqSF1MQtB2d5wlH+E1gLHhmb70
0/nJtSU35nnFyfQWp/Ys0UuczNdK/AiIO316T/fDcPFiTEOlQzW+
-----END RSA PRIVATE KEY-----
'''
public_key='''
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA29Np5JxV+JdzqaC189V/
La45ot8oydCBIp1S7lOUbMB/hjfb3LgLCLu4LiuOVFOgnU+dI9aB+3AdEkkWXU5Z
KZRnYwOFmMog6uz+Qaaskvz+9UM+Js9FlJC5EFUcS2URkGo7QK0nW8OpFPNaR59N
WfwJRR8khpalt818dbJNNSRSkppjpTdFIMR5YmUjQtJgSJ+vQl9AjNjFkcgIl+rq
XDYmp6vjEyA1vyrFpsaysU6uBetKohQRMXUdZoweMwLBgaBV+I0Gr5UtQNBUT//7
R2yZWaxRZFmRjYrtAAdWE9VN7WLVqlfCJgqHa1prjdlxagYj6PFgyut4qIQgYFWM
3wIDAQAB
-----END PUBLIC KEY-----
'''

DROPBOX_ACCESS_TOKEN = os.getenv("DROPBOX_ACCESS_TOKEN", "")


# =========================================================
# EAN-13 BARCODE
# =========================================================

def calculate_ean13_check_digit(first_twelve: str) -> str:
    """
    Menghitung check digit EAN-13.
    Input harus 12 digit.
    """

    if not first_twelve.isdigit():
        raise ValueError("EAN-13 harus terdiri dari angka.")

    if len(first_twelve) != 12:
        raise ValueError(
            f"EAN-13 membutuhkan 12 digit sebelum check digit. "
            f"Diterima: {len(first_twelve)} digit."
        )

    total = 0

    for idx, ch in enumerate(first_twelve):
        digit = int(ch)

        # Posisi 1,3,5,... = x1
        # Posisi 2,4,6,... = x3
        if idx % 2 == 0:
            total += digit
        else:
            total += digit * 3

    check_digit = (10 - (total % 10)) % 10

    return str(check_digit)


def generate_ean13_barcode(prefix: str = "899") -> str:
    """
    Generate barcode EAN-13.

    Prefix 899 digunakan sebagai prefix GS1 Indonesia.
    """

    if not prefix.isdigit():
        raise ValueError("Prefix barcode harus berupa angka.")

    if len(prefix) >= 12:
        raise ValueError(
            "Panjang prefix harus kurang dari 12 digit."
        )

    remaining_len = 12 - len(prefix)

    random_digits = "".join(
        str(random.randint(0, 9))
        for _ in range(remaining_len)
    )

    base_12 = f"{prefix}{random_digits}"

    check_digit = calculate_ean13_check_digit(base_12)

    barcode_value = f"{base_12}{check_digit}"

    return barcode_value


def validate_ean13(barcode_value: str) -> bool:
    """
    Validasi barcode EAN-13.
    """

    if not barcode_value.isdigit():
        return False

    if len(barcode_value) != 13:
        return False

    expected_check_digit = calculate_ean13_check_digit(
        barcode_value[:12]
    )

    return expected_check_digit == barcode_value[-1]


def generate_barcode_image(
    barcode_value: str,
    output_dir,
    barcode_type: str = "ean13",
) -> str:
    """
    Generate barcode PNG.

    Return:
        full path file PNG
    """

    # Pastikan directory ada
    output_dir = os.path.abspath(str(output_dir))
    os.makedirs(output_dir, exist_ok=True)

    # Validasi EAN13
    if barcode_type.lower() == "ean13":
        if not validate_ean13(barcode_value):
            raise ValueError(
                f"Barcode EAN-13 tidak valid: {barcode_value}"
            )

    # Ambil class barcode
    try:
        barcode_cls = barcode.get_barcode_class(
            barcode_type.lower()
        )
    except Exception as e:
        raise RuntimeError(
            f"Gagal mengambil barcode class "
            f"'{barcode_type}': {e}"
        ) from e

    if barcode_cls is None:
        raise RuntimeError(
            f"Barcode class '{barcode_type}' tidak ditemukan."
        )

    # Pastikan ImageWriter tersedia
    if ImageWriter is None:
        raise RuntimeError(
            "ImageWriter tidak tersedia. "
            "Install python-barcode dan Pillow."
        )

    # Nama file tanpa .png
    output_base = os.path.join(
        output_dir,
        f"barcode_{barcode_value}"
    )

    try:
        writer = ImageWriter()

        generated = barcode_cls(
            barcode_value,
            writer=writer
        )

        saved_path = generated.save(output_base)

    except Exception as e:
        raise RuntimeError(
            f"Gagal generate barcode '{barcode_value}': {e}"
        ) from e

    return saved_path


# =========================================================
# DATE / TIME
# =========================================================

async def create_time_format(date):
    """
    Convert YYYY-MM-DD menjadi datetime.
    """

    parts = date.split("-")

    if len(parts) != 3:
        raise ValueError(
            "Format tanggal harus YYYY-MM-DD"
        )

    year = int(parts[0])
    month = int(parts[1])
    day = int(parts[2])

    return datetime.datetime(
        year,
        month,
        day,
        0,
        0
    )


# =========================================================
# PASSWORD
# =========================================================

async def hash_password(pw: str) -> str:
    pw = pw.strip()

    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(
        pw.encode(),
        salt
    )

    return hashed.decode()


async def check_password(
    pw_input: str,
    stored_hash: str
) -> bool:

    pw_input = pw_input.strip()

    return bcrypt.checkpw(
        pw_input.encode(),
        stored_hash.encode()
    )


# =========================================================
# DROPBOX
# =========================================================

dbx = None


def connect_to_dropbox(token):
    global dbx

    if not token:
        print("Dropbox token kosong.")
        return None

    try:
        dbx = dropbox.Dropbox(token)

        # Test koneksi
        dbx.users_get_current_account()

        print(
            "Connected to Dropbox successfully"
        )

        return dbx

    except Exception as e:
        print(
            f"Dropbox connection error: {e}"
        )

        dbx = None

        return None


def upload_file_dropbox(
    token,
    file,
    filename
):

    global dbx

    dbx = connect_to_dropbox(token)

    if dbx is None:
        return ""

    try:

        with open(file, "rb") as f:

            dbx.files_upload(
                f.read(),
                f"/portoweb/{filename}",
                overwrite=True
            )

        settings = dropbox.sharing.SharedLinkSettings(
            requested_visibility=
            dropbox.sharing.RequestedVisibility.public
        )

        try:

            link = (
                dbx.sharing_create_shared_link_with_settings(
                    f"/portoweb/{filename}",
                    settings
                )
            )

        except Exception:

            links = (
                dbx.sharing_list_shared_links(
                    path=f"/portoweb/{filename}"
                )
            )

            if not links.links:
                raise

            link = links.links[0]

        preview_link = link.url.replace(
            "&dl=0",
            "&raw=1"
        )

        return preview_link

    except Exception as e:

        print(
            f"Dropbox upload error: {e}"
        )

        return ""


def delete_file_dropbox(
    token,
    path
):

    global dbx

    try:

        dbx = connect_to_dropbox(token)

        if dbx is None:
            return False

        dbx.files_delete_v2(path)

        return True

    except Exception as e:

        print(
            f"Dropbox delete error: {e}"
        )

        return False


# =========================================================
# PAGINATION
# =========================================================

async def make_pagination(
    total,
    page,
    limit
):

    total = int(total)
    page = int(page)
    limit = int(limit)

    if limit <= 0:
        limit = 10

    if page <= 0:
        page = 1

    total_pages = math.ceil(
        total / limit
    ) if total > 0 else 0

    pagination = {}

    # NEXT
    pagination["next"] = (
        page + 1
        if page < total_pages
        else None
    )

    # PREVIOUS
    pagination["prev"] = (
        page - 1
        if page > 1
        else None
    )

    # PAGE NUMBERS
    pagination["nums"] = []

    start_page = (
        ((page - 1) // 10) * 10
    ) + 1

    end_page = min(
        start_page + 9,
        total_pages
    )

    for i in range(
        start_page,
        end_page + 1
    ):
        pagination["nums"].append(i)

    return pagination