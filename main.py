from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from langgraph.graph import Graph
from state import ComicState
from nodes import (
    load_pdf_node,
    pdf_to_images_node,
    page_description_node,
    story_aggregator_node,
    narration_generator_node,
    narration_segmenter_node,
    relevance_matcher_node,
    panel_extractor_node,
    timing_caption_node,
    video_builder_node,
)



def build_comic_graph():
    graph = Graph()

    graph.add_node("load_pdf", load_pdf_node)
    # graph.add_node("pdf_to_images", pdf_to_images_node)
    graph.add_node("page_descriptions", page_description_node)
    graph.add_node("story_aggregator", story_aggregator_node)
    graph.add_node("narration_generator", narration_generator_node)
    graph.add_node("narration_segmenter", narration_segmenter_node)
    graph.add_node("relevance_matcher", relevance_matcher_node)
    graph.add_node("panel_extractor", panel_extractor_node)
    graph.add_node("timing_caption", timing_caption_node)
    graph.add_node("video_builder", video_builder_node)

    # wiring order
    graph.add_edge("load_pdf", "page_descriptions")
    # graph.add_edge("pdf_to_images", "")
    graph.add_edge("page_descriptions", "story_aggregator")
    graph.add_edge("story_aggregator", "narration_generator")
    graph.add_edge("narration_generator", "narration_segmenter")
    graph.add_edge("narration_segmenter", "relevance_matcher")
    graph.add_edge("relevance_matcher", "panel_extractor")
    graph.add_edge("panel_extractor", "timing_caption")
    graph.add_edge("timing_caption", "video_builder")

    graph.set_entrypoint("load_pdf")
    graph.set_finishpoint("video_builder")

    return graph
