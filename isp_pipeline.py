"""
File: isp_pipeline.py
Description: Executes the complete pipeline
Code / Paper  Reference:
Author: 10xEngineers Pvt Ltd

Modified by Naythan Ramos - 2026
------------------------------------------------------------
"""
from infinite_isp import InfiniteISP
import argparse

DEFAULT_CONFIG_PATH = "./config/configs.yml"
DEFAULT_RAW_DATA = "./in_frames/normal"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Infinite ISP pipeline.")
    parser.add_argument(
        "img_path",
        nargs="?",
        default=None,
        help="Path to a specific raw image file to process"
    )
    parser.add_argument(
        "--config",
        default=DEFAULT_CONFIG_PATH,
        help=f"Path to the config file (default: {DEFAULT_CONFIG_PATH})"
    )
    args = parser.parse_args()

    infinite_isp = InfiniteISP(DEFAULT_RAW_DATA, args.config)
    infinite_isp.execute(img_path=args.img_path)