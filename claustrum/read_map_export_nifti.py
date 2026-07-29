"""Read BrainVoyager vmr and export nifti."""

import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint

FILE = "/mnt/f/SUB01_FCLAUSTRUM/derivatives/func/sess-03/stats_9runs_block.map"

# =============================================================================
# Load NIFTI as reference
NII_REF = "/mnt/f/SUB01_FCLAUSTRUM/derivatives/func/sess-03/fcla00/sub-01_task-fcla_acq-2depimb2_PA_run-00_SCSTBL_3DMCTS_THPGLMF3c.nii.gz"
nii = nb.load(NII_REF)

# Load map
header, data = bvbabel.map.read_map(FILE)
data = data[::-1, ::-1, :]
# data[data < 1] = 0

# See header information
pprint.pprint(header)

# Export nifti
basename = FILE.split(os.extsep, 1)[0]
outname = "{}_bvbabel.nii.gz".format(basename)
img = nb.Nifti1Image(data, affine=nii.affine, header=nii.header)
nb.save(img, outname)

print("Finished.")
