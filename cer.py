from jiwer import cer

def ccer (cac_cap):
    cau_dung = []
    cau_sai = []
    phan_tram = 0
    for dung, sai in cac_cap:
        cau_dung.append(dung)
        cau_sai.append(sai)
    phan_tram = cer (cau_dung, cau_sai)
    return phan_tram * 100
