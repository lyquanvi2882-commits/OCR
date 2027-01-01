from pathlib import Path
from test_ocr import *
from cer import ccer
thu_muc = Path("data")
cac_cap_tesseract = []
cac_cap_vietocr = []
for thu_muc_con in sorted(thu_muc.iterdir()):
    for duong_dan_anh in sorted(thu_muc_con.glob("*.jpg")):
        duong_dan_nhan = duong_dan_anh.with_suffix(".txt")
        # utf-8-sig dùng để loại bỏ mấy cái dấu ma
        cau_dung = duong_dan_nhan.read_text(encoding="utf-8-sig").strip()
        # tesseract
        cau_doc_tesseract = ttesseract(duong_dan_anh)
        cap_tesseract = (cau_dung, cau_doc_tesseract)
        cac_cap_tesseract.append(cap_tesseract)


        cau_doc_vietocr = vvietocr(duong_dan_anh)
        cap_vietocr = (cau_dung, cau_doc_vietocr)
        cac_cap_vietocr.append(cap_vietocr)
print (f"Tessract: {len(cac_cap_tesseract)}")
print (f"Vietocr: {len(cac_cap_vietocr)}")
print(f"Tesseract: {ccer(cac_cap_tesseract)}")
print (f"Vietocr: {ccer(cac_cap_vietocr)}")






