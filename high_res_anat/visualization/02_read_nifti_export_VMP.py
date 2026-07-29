"""Read NIFTI and create VMP"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint
from copy import copy

# Load the reference vmp
TEMPLATE = "/mnt/f/processed_HEI/adv_processing/07_visualization/template.vmp"
NII_FILE = "/mnt/f/processed_HEI/adv_processing/07_visualization/volume-render/sub-01_stats_ON_OFF_2x_bvbabel_warped_anat_WB_ROI_masked.nii.gz"
header, data = bvbabel.vmp.read_vmp(TEMPLATE)
print(np.shape(data))

# pprint.pprint(header)
# n_map = 1

# Load nifti (that contains statistical maps)
nii = nb.load(NII_FILE)
nii_data = np.asarray(nii.dataobj)
dims = np.shape(nii_data)
# new_data = np.zeros([dims[0], dims[1], dims[2], n_map])
new_data = np.zeros([dims[0], dims[1], dims[2]])
new_data = nii_data

# print(np.shape(new_data))

# # Update data
# for itmap in range(0, n_map):
#     new_data[..., itmap] = nii_data

# Update header information
new_header = copy(header)
new_header["DimX"] = dims[1]
new_header["DimY"] = dims[2]
new_header["DimZ"] = dims[0]

new_header["XEnd"] = dims[1]
new_header["YEnd"] = dims[2]
new_header["ZEnd"] = dims[0]

new_header["XStart"] = 0
new_header["YStart"] = 0
new_header["ZStart"] = 0

pprint.pprint(new_header)
#
# Write VMP
basename = NII_FILE.split(os.extsep, 1)[0]
outname = "{}_bvbabel.vmp".format(basename)
bvbabel.vmp.write_vmp(outname, new_header, new_data)

print("Finished.")
