"""Invert contrast"""

import os
import nibabel as nb
import numpy as np
from scipy.ndimage import morphology, generate_binary_structure
from scipy.ndimage import gaussian_filter


SUBJ = ['sub-02', 'sub-03', 'sub-04', 'sub-05']
# SUBJ = ['sub-02']

for su in SUBJ:
	DATA_NII ="/mnt/e/PREDICTION/{}/sess-01/derivatives/segmentation/freesurfer/{}_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean.nii.gz".format(su, su)

	DATA_MASK ="/mnt/e/PREDICTION/{}/sess-01/derivatives/segmentation/freesurfer/{}_mask_bet_mask_resliced_NN.nii.gz".format(su, su)

	# Load data
	nii = nb.load(DATA_MASK)
	bmask = np.asarray(nii.dataobj)

	nii = nb.load(DATA_NII)
	data = np.asarray(nii.dataobj)

	data_inv = 1 / data

	idx = bmask == 1
	#
	vmin = np.min(data_inv[idx].flatten())
	vmax = np.max(data_inv[idx].flatten())

	print('{} {}'.format(vmin, vmax))

	temp1 = np.subtract(data_inv, vmin)
	temp2 = np.divide(temp1, (vmax-vmin))

	temp2[bmask == 0] = 0

	# Save as nifti
	print('Save nifti for subject {}'.format(su))

	basename, ext = nii.get_filename().split(os.extsep, 1)
	out = nb.Nifti1Image(temp2, header=nii.header, affine=nii.affine)
	nb.save(out, "{}_recip2.{}".format(basename, ext))
