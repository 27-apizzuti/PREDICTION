"""Maximum intensity projection over one dimension for a window."""

import os
import numpy as np
from nibabel import load, Nifti1Image, save

nii = load("/mnt/h/PREDICTION/sub-01/sess-01/derivatives/segmentation/freesurfer/visuals/sub-01_sess-01_acq-tof_run-01_dir-RL_part-mag_reg_NN_brainmasked.nii.gz")

w = 65  # window

# data = (nii.get_fdata()).astype("int")
data = nii.get_fdata()
dims = data.shape

# -----------------------------------------------------------------------------
suffix = 'maip_{}_x'.format(w)
temp = np.zeros(dims)
for i in range(w, dims[0]-w):
    temp[i, :, :] = np.max(data[i-w:i+w, :, :], axis=0)

print('Saving x...')
img = Nifti1Image(temp, affine=nii.affine, header=nii.header)
temp = None
basename, ext = nii.get_filename().split(os.extsep, 1)
out_name = '{}_{}.{}'.format(basename, suffix, ext)
save(img, out_name)

# -----------------------------------------------------------------------------
suffix = 'maip_{}_y'.format(w)
temp = np.zeros(dims)
for i in range(w, dims[1]-w):
    temp[:, i, :] = np.max(data[:, i-w:i+w, :], axis=1)

print('Saving y...')
img = Nifti1Image(temp, affine=nii.affine, header=nii.header)
temp = None
basename, ext = nii.get_filename().split(os.extsep, 1)
out_name = '{}_{}.{}'.format(basename, suffix, ext)
save(img, out_name)

# -----------------------------------------------------------------------------
suffix = 'maip_{}_z'.format(w)
temp = np.zeros(dims)
for i in range(w, dims[2]-w):
    temp[:, :, i] = np.max(data[:, :, i-w:i+w], axis=2)

print('Saving z...')
img = Nifti1Image(temp, affine=nii.affine, header=nii.header)
temp = None
basename, ext = nii.get_filename().split(os.extsep, 1)
out_name = '{}_{}.{}'.format(basename, suffix, ext)
save(img, out_name)

print('Finished.')
