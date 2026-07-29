"""Read BrainVoyager FMR file format and create nifti"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import glob

# =============================================================================
POS_X = "/mnt/f/downloads/sub-01_VASO/sub-01_prf_x_coords_resliced.nii.gz"
POS_Y = "/mnt/f/downloads/sub-01_VASO/sub-01_prf_y_coords_resliced.nii.gz"
outname2 = "/mnt/f/downloads/sub-01_VASO/test_coord.nii.gz"

X_RANGE = [1, 2.5]
Y_RANGE = [-1.75, 1.75]

nii = nb.load(POS_X)
niix_data = np.asarray(nii.dataobj)

niix_data[niix_data < X_RANGE[0]] = 0
niix_data[niix_data > X_RANGE[1]] = 0
niix_data[niix_data!=0] = 1 

nii = nb.load(POS_Y)
niiy_data = np.asarray(nii.dataobj)
dims = np.shape(niiy_data)
new_nifti = np.zeros(dims)


niiy_data[niiy_data < Y_RANGE[0]] = 0
niiy_data[niiy_data > Y_RANGE[1]] = 0
niiy_data[niiy_data!=0] = 1 

new_nifti = niiy_data + niix_data

print('Save')
img = nb.Nifti1Image(new_nifti, affine=nii.affine, header=nii.header)
nb.save(img, outname2)



print("Finished.")
