from typing import List, Dict, Any, Optional
import os
import zipfile, rarfile, tarfile
from PIL import Image

rarfile.UNRAR_TOOL = "unrar"


def collect_images(folder):
    images = []
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            images.append(os.path.join(folder, f))
    return images

def detect_cbf_type(filepath):
    if zipfile.is_zipfile(filepath):
        return "zip"
    try:
        if rarfile.is_rarfile(filepath):
            return "rar"
    except:
        pass
    if tarfile.is_tarfile(filepath):
        return "tar"
    return "unknown"

def extract_cbr(filepath, output_dir):
    rf = rarfile.RarFile(filepath)
    rf.extractall(output_dir)

def extract_cbz(filepath, output_dir):
    with zipfile.ZipFile(filepath, 'r') as z:
        z.extractall(output_dir)