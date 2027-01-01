from jiwer import cer

def ccer (cac_cap):
    cau_dung = []
    cau_sai = []
    for dung, sai in cac_cap:
        cau_dung.append(dung)
        cau_sai.append(sai)
    ti_le = cer (cau_dung, cau_sai)
    return ti_le * 100
