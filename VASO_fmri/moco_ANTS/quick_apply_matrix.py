"""
Created on Mon 29 Aug

Apply multiple transformation matrices at once
for motion correction

@author: apizz
"""
# Import libraries
import ants
import numpy as np
import nibabel as nb
import os
import glob

print("****Apply transformation all at once****")

# # //Define inputs
reference_nifti = "/mnt/f/processed_HEI/combined/to_register/WB_struc.nii.gz"
moving_nifti = "/mnt/f/processed_HEI/combined/to_register/high_res_struc_0p2_reference.nii.gz"
TRX = "/mnt/f/processed_HEI/combined/to_register/slab_to_WB.txt"
out_name = "/mnt/f/processed_HEI/combined/to_register/high_res_slab_to_WB.nii.gz"  


# // Apply
reference = ants.image_read(reference_nifti)
moving = ants.image_read(moving_nifti)
mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=[TRX], interpolator='bSpline')
ants.image_write(mywarpedimage, out_name)



# # //Define inputs
# reference_nifti = "/mnt/f/processed_HEI/combined/to_register/WB_struc.nii.gz"
# moving_nifti = "/mnt/f/processed_HEI/combined/to_register/lowres_struc.nii.gz"
# TRX = "/mnt/f/processed_HEI/combined/to_register/lowres_to_WB.txt"
# out_name = "/mnt/f/processed_HEI/combined/to_register/lowres_struc_to_WB.nii.gz"  

# # // Apply
# reference = ants.image_read(reference_nifti)
# moving = ants.image_read(moving_nifti)
# mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=[TRX], interpolator='bSpline')
# ants.image_write(mywarpedimage, out_name)



# # //Define inputs
# reference_nifti = "/mnt/f/processed_HEI/combined/to_register/high_res_struc_0p2_reference.nii.gz"
# moving_nifti = "/mnt/f/processed_HEI/combined/to_register/WB_struc.nii.gz"
# TRX = "/mnt/f/processed_HEI/combined/to_register/slab_to_WB.txt"
# out_name = "/mnt/f/processed_HEI/combined/to_register/WB_struc_to_slab.nii.gz"  


# # // Apply
# reference = ants.image_read(reference_nifti)
# moving = ants.image_read(moving_nifti)
# mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=[[TRX, 1]], interpolator='bSpline')
# ants.image_write(mywarpedimage, out_name)


# antsApplyTransforms -d 3 -i high_res_struc_0p2_reference.nii.gz -r lowres_struc.nii.gz -t lowtoWB.txt -t WB_to_slab.txt -o test.nii.gz



# Load data and compute average used for reference

# Find dimensions

# fileinput = "/mnt/f/processed_KRI/fmri/moco/sess-1/singleRun/run-0/warped/sub-04_task-vistap_acq-3depi_run-01_dir-RO_vol_0_warped.nii.gz"
# vols = 160

# nii = nb.load(fileinput)
# data = nii.get_fdata()
# dims = np.shape(data)
# warped = np.zeros([dims[0], dims[1], dims[2], vols])
# warped[..., 0] = data

# for itvol in range(1, vols):
# 	inputname = "/mnt/f/processed_KRI/fmri/moco/sess-1/singleRun/run-0/warped/sub-04_task-vistap_acq-3depi_run-01_dir-RO_vol_{}_warped.nii.gz".format(itvol)
# 	nii = nb.load(inputname)
# 	data2 = nii.get_fdata()
# 	warped[..., itvol] = data2

# mean = np.mean(warped, -1)

# img = nb.Nifti1Image(warped, header=nii.header, affine=nii.affine)
# warped_moco = "/mnt/f/processed_KRI/fmri/moco/sess-1/singleRun/run-0/sub-04_task-vistap_acq-3depi_run-01_dir-RO_warped.nii.gz"
# warped_moco_mean = "/mnt/f/processed_KRI/fmri/moco/sess-1/singleRun/run-0/sub-04_task-vistap_acq-3depi_run-01_dir-RO_warped_mean.nii.gz"

# # nb.save(img, warped_moco)

# img = nb.Nifti1Image(mean, header=nii.header, affine=nii.affine)
# nb.save(img, warped_moco_mean)





antsApplyTransforms -d 3 -i /mnt/f/processed_HEI/combined/lowres/lowres_act.nii \
-o /mnt/f/processed_HEI/combined/lowres/lowres_act_warped.nii.gz -r /mnt/f/processed_HEI/combined/lowres/high_res_struc_0p2_reference.nii.gz -t /mnt/f/processed_HEI/combined/to_register/Syn-01/WB_registered_1Warp.nii.gz -t /mnt/f/processed_HEI/combined/to_register/Syn-01/WB_registered_0GenericAffine.mat -t /mnt/f/processed_HEI/combined/to_register/Syn-01/lowres_to_WB.txt


antsApplyTransforms -d 3 -i /mnt/f/processed_HEI/combined/WB/WB_act.nii \
-o /mnt/f/processed_HEI/combined/WB/WB_act_warped.nii.gz -r /mnt/f/processed_HEI/combined/lowres/high_res_struc_0p2_reference.nii.gz /mnt/f/processed_HEI/combined/to_register/Syn-01/WB_registered_1Warp.nii.gz -t /mnt/f/processed_HEI/combined/to_register/Syn-01/WB_registered_0GenericAffine.mat 
