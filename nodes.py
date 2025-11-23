from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import os
import zipfile, rarfile, tarfile
from PIL import Image
from utils.extract import collect_images, detect_cbf_type, extract_cbr, extract_cbz


class ComicState(BaseModel):
    pdf_path: Optional[str] = None
    page_images: List[str] = []
    page_descriptions: List[str] = []
    story_summary: Optional[str] = None
    narration_text: Optional[str] = None
    narration_segments: List[str] = []
    matched_pages: List[str] = []
    panels: List[str] = []
    captions: Optional[str] = None
    video_path: Optional[str] = None


def load_pdf_node(state: ComicState) -> ComicState:

    comic_data_path = 'data/'
    out_dir = "cbr"
    img_dir = "images"

    os.makedirs(out_dir, exist_ok=True)

    cbf_zip_path = None

    for zip_file in os.listdir(comic_data_path):
        if zip_file.lower().endswith(".zip"):
            cbf_zip_path = os.path.join(comic_data_path, zip_file)
            break

    extract_cbz(cbf_zip_path, out_dir)

    for filename in os.listdir(out_dir):
        for files in os.listdir(os.path.join(out_dir, filename)):
            if files.lower().endswith(".cbr"):
                cbr_path = os.path.join(out_dir, filename, files)
                extract_cbr(cbr_path, img_dir)
                state.page_images = collect_images(img_dir)


    print(state.page_images)
    return state

# def pdf_to_images_node(state: ComicState) -> ComicState:
#     # TODO: convert PDF pages → images (pdf2image)
#     return state

def page_description_node(state: ComicState) -> ComicState:
    # TODO: run VLM per page (Qwen-VL / LLaVA)
    return state

def story_aggregator_node(state: ComicState) -> ComicState:
    # TODO: merge page summaries into one story representation
    return state

def narration_generator_node(state: ComicState) -> ComicState:
    # TODO: generate 1-minute narration
    return state

def narration_segmenter_node(state: ComicState) -> ComicState:
    # TODO: split narration into lines/sections
    return state

def relevance_matcher_node(state: ComicState) -> ComicState:
    # TODO: embeddings + cosine similarity match narration ↔ pages
    return state

def panel_extractor_node(state: ComicState) -> ComicState:
    # TODO: detect and crop comic panels from selected pages
    return state

def timing_caption_node(state: ComicState) -> ComicState:
    # TODO: generate captions or derive SRT timings
    return state

def video_builder_node(state: ComicState) -> ComicState:
    # TODO: pan/zoom editing + composition (MoviePy/FFmpeg)
    return state


if __name__ == "__main__":
    state = ComicState()
    load_pdf_node(state)