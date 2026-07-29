"""Read NIFTI and create VMP"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint
from copy import copy

# Load the reference vmp
TEMPLATE = "/mnt/f/processed_HEI/adv_processing/07_visualization/template.vmp"
NII_FILE = "/mnt/f/processed_HEI/adv_processing/07_visualization/volume-render/version-05/sub-01_stats_ON_OFF_2x_bvbabel_warped_anat_WB_ROI-mask-05.nii.gz"
header, data = bvbabel.vmp.read_vmp(TEMPLATE)
print(np.shape(data))

# pprint.pprint(header)
# n_map = 1

# Load nifti (that contains statistical maps)
nii = nb.load(NII_FILE)
nii_orig = np.asarray(nii.dataobj)
dims = np.shape(nii_orig)

nii_orig = nii_orig[::-1, :, :]

# Cubic bounding box is needed bir BV to visualize the VMP
dims_max = np.max(dims)
nii_data = np.zeros([dims_max, dims_max, dims_max])
dxs = (dims_max - dims[0]) // 2
dys = (dims_max - dims[1]) // 2
dzs = (dims_max - dims[2]) // 2
dxe = dxs + dims[0]
dye = dys + dims[1]
dze = dzs + dims[2]
nii_data[dxs:dxe, dys:dye, dzs:dze] = nii_orig
nii_orig = None

print(np.shape(nii_data))

# Update header information
new_header = copy(header)
new_header["DimX"] = dims_max
new_header["DimY"] = dims_max
new_header["DimZ"] = dims_max

new_header["XEnd"] = dims_max
new_header["YEnd"] = dims_max
new_header["ZEnd"] = dims_max

new_header["XStart"] = 0
new_header["YStart"] = 0
new_header["ZStart"] = 0

pprint.pprint(new_header)
#
# Write VMP
basename = NII_FILE.split(os.extsep, 1)[0]
outname = "{}_bvbabel_square.vmp".format(basename)
bvbabel.vmp.write_vmp(outname, new_header, nii_data)

print("Finished.")
