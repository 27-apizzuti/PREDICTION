"""Script to generate stimulation protocols for each participant"""

import random
import json
from pathlib import Path
from collections import defaultdict

# ============================
# Helpers

def valid_order(blocks):
    for i in range(1, len(blocks)):
        if (blocks[i]["paradigm"] == blocks[i-1]["paradigm"] and
            blocks[i]["condition"] == blocks[i-1]["condition"]):
            return False
    return True


# ============================
# Experimental setup

nr_templates = 3  # MUST be 3 for full jitter counterbalancing

paradigms = ["kanizsa", "watercolor", "apparent_motion"]
conditions = ["illusion", "control"]
repetitions = 2  # per stimulus

# list of unique stimuli
stimuli = [(p, c) for p in paradigms for c in conditions]


designs = []

# ============================
# Generate designs

for template_idx in range(nr_templates):

    # ---- build blocks
    blocks = []
    for paradigm, condition in stimuli:
        for _ in range(repetitions):
            blocks.append({
                "paradigm": paradigm,
                "condition": condition
            })

    # ---- pseudo-randomize order
    randomized = False
    while not randomized:
        random.shuffle(blocks)
        randomized = valid_order(blocks)

    # ---- group block indices by stimulus
    stim_indices = defaultdict(list)
    for idx, block in enumerate(blocks):
        key = (block["paradigm"], block["condition"])
        stim_indices[key].append(idx)

    # ---- assign jitters stimulus-wise
    for stim_idx, stim in enumerate(stimuli):
        idx1, idx2 = stim_indices[stim]

        j1 = (stim_idx + template_idx) % 3
        j2 = (j1 + 1) % 3  # ensure different jitter within run

        blocks[idx1]["jitter"] = j1
        blocks[idx2]["jitter"] = j2

    designs.append(blocks)


# ============================
# Save designs

design_dir = Path("C:\\Users\\apizz\\Documents\\gdrive\\PREDICTION\\VASO_fMRI_pilot\\stimulation\\designs")
design_dir.mkdir(exist_ok=True)

for run_idx, blocks in enumerate(designs, start=1):
    fname = design_dir / f"3paradigms_stimulation_pattern_{run_idx}.json"
    with open(fname, "w") as f:
        json.dump(blocks, f, indent=2)