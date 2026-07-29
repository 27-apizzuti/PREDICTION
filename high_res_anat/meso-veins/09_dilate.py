
"""Polish segmentations through morphology and smoothing."""

import os
import nibabel as nb
import numpy as np
from scipy.ndimage import morphology, generate_binary_structure
from scipy.ndimage import gaussian_filter
import subprocess


SUBJ = ['sub-01']
DIL_STEPS = [15]

for su in SUBJ:

	# // Mask to dilate
	MASK = "/mnt/e/PREDICTION/{}/sess-01/derivatives/segmentation/freesurfer/visuals/brainmask_NN.nii.gz".format(su, su)
	
	# // mesoveins to mask 
	# DATA_NII ="/mnt/e/PREDICTION/{}/sess-01/derivatives/segmentation/freesurfer/{}_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2.nii.gz".format(su, su)

	# Load data
	# nii = nb.load(DATA_NII)
	# data_mesoveins = np.asarray(nii.dataobj)

	# Load data
	nii = nb.load(MASK)
	data = np.asarray(nii.dataobj)

	# Separate tissues
	tissue_idx = data == 1
	tissue = data

	struct = generate_binary_structure(3, 1)  # 1 jump neighbourbhood

	for dil in DIL_STEPS:
		print('Working on {}, dilation {} x'.format(su, dil))

		# Polish white matter
		print('Dilation ')
		# tissue = morphology.binary_dilation(tissue, structure=struct, iterations=dil)
		tissue = morphology.binary_erosion(tissue, structure=struct, iterations=dil)

		out = tissue

		# Save as nifti
		print('Save nifti ')

		basename, ext = nii.get_filename().split(os.extsep, 1)
		out = nb.Nifti1Image(out.astype(int), header=nii.header, affine=nii.affine)
		nb.save(out, "{}_ero{}.{}".format(basename, dil, ext))

		# # // Apply mask
		# print('Apply mask to mesoveins')
		# data_mask = np.multiply(data_mesoveins, tissue)
		# out = nb.Nifti1Image(data_mask, header=nii.header, affine=nii.affine)
		# nb.save(out, "{}_dil{}_mesoveins.{}".format(basename, dil, ext))


print('Finished.')
