from tcia_utils import nbia
from tqdm import tqdm

manifest_path = "./Dataset/Pancreas-CT-20200910.tcia"

# 1. Extract the Series Instance UIDs from the .tcia manifest file
with open(manifest_path, "r") as f:
    lines = [line.strip() for line in f if line.strip()]

# Manifest files have metadata headers (containing '=') followed by the list of UIDs
series_uids = [line for line in lines if "=" not in line]

# 2. Download each series with a tqdm progress bar
for uid in tqdm(series_uids, desc="Downloading Pancreas-CT", unit="series"):
    nbia.downloadSeries([uid], input_type="list")
