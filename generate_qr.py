import os
import qrcode


def generate_qr_code(data: str, output_path: str) -> str:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    image.save(output_path)
    return output_path


if __name__ == "__main__":
    generate_qr_code("https://example.com/results/20240123", os.path.join("static", "qr", "result_qr.png"))
