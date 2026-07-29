"""Polish segmentations through morphology and smoothing."""

import os
import nibabel as nb
import numpy as np
from scipy.ndimage import morphology, generate_binary_structure
from scipy.ndimage import gaussian_filter


SEG ="/mnt/e/PREDICTION/sub-01/sess-01/derivatives/segmentation/freesurfer/sub-01_claustrum_mask_dl_bilateral.nii.gz"

# Load data
nii = nb.load(SEG)
data = np.asarray(nii.dataobj)

# Separate tissues
tissue_idx = data == 1
tissue = data

struct = generate_binary_structure(3, 1)  # 1 jump neighbourbhood

# Polish white matter
print('Dilation ')
tissue = morphology.binary_dilation(tissue, structure=struct, iterations=5)

#
print('Gaussian filter ')
tissue = gaussian_filter(tissue.astype(float), sigma=1)
tissue[tissue < 0.5] = 0

print('Erosion ')
tissue = morphology.binary_erosion(tissue, structure=struct, iterations=5)

# Composit output image
# out = np.full(data.shape, 1)
out = tissue

# Save as nifti
print('Save nifti ')

basename, ext = nii.get_filename().split(os.extsep, 1)
out = nb.Nifti1Image(out.astype(int), header=nii.header, affine=nii.affine)
nb.save(out, "{}_polish.{}".format(basename, ext))

print('Finished.')
