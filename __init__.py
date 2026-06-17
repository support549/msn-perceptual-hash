"""
MSN Perceptual Hash — ComfyUI custom node package.

Registers MSNPerceptualHash for pHash/dHash duplicate detection in the MSN pipeline.
"""

import os
import sys

CURRENT_DIR = os.path.dirname(os.path.realpath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from perceptual_hash import MSNPerceptualHash

NODE_CLASS_MAPPINGS = {
    "MSNPerceptualHash": MSNPerceptualHash,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "MSNPerceptualHash": "MSN Perceptual Hash (pHash / dHash)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
