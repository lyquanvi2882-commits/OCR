import pytesseract
from PIL import Image
from vietocr.tool.config import Cfg
from vietocr.tool.predictor import Predictor

config = Cfg.load_config_from_name("vgg_transformer")
config["device"] = "cpu"
predictor = Predictor(config)

def ttesseract(image):
    anh = Image.open(image).convert("RGB")
    return pytesseract.image_to_string(anh, lang = "vie", config = "--psm 7").strip()


def vvietocr(image):
    anh = Image.open(image).convert("RGB")
    return predictor.predict(anh).strip()
