"""Invert contrast"""

import os
import nibabel as nb
import numpy as np
import subprocess


SEG = "/mnt/e/PREDICTION/sub-02/sess-01/derivatives/segmentation/freesurfer/sub-02_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2.nii.gz"
MASK = "/mnt/e/PREDICTION/sub-02/sess-01/derivatives/segmentation/freesurfer/sub-02_claustrum_mask_dl_left_pt175.nii.gz"

out_file = "/mnt/e/PREDICTION/sub-02/sess-01/derivatives/segmentation/freesurfer/sub-02_part-mag_ME3DEPI_claustrum_mask_dl_left_pt175.nii.gz"


# Prepare command
command = "fslmaths {} ".format(SEG)
command += "-mas {} ".format(MASK)
command += "{}".format(out_file)

# Execute command
subprocess.run(command, shell=True, check=True)


print('Finished.')


SEG = "/mnt/e/PREDICTION/sub-03/sess-01/derivatives/segmentation/freesurfer/sub-03_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2.nii.gz"
MASK = "/mnt/e/PREDICTION/sub-03/sess-01/derivatives/segmentation/freesurfer/sub-03_claustrum_mask_dl_left_pt175.nii.gz"

out_file = "/mnt/e/PREDICTION/sub-03/sess-01/derivatives/segmentation/freesurfer/sub-03_part-mag_ME3DEPI_claustrum_mask_dl_left_pt175.nii.gz"


# Prepare command
command = "fslmaths {} ".format(SEG)
command += "-mas {} ".format(MASK)
command += "{}".format(out_file)

# Execute command
subprocess.run(command, shell=True, check=True)



SEG = "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/segmentation/freesurfer/sub-04_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2.nii.gz"
MASK = "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/segmentation/freesurfer/sub-04_claustrum_mask_dl_left_pt175.nii.gz"

out_file = "/mnt/e/PREDICTION/sub-04/sess-01/derivatives/segmentation/freesurfer/sub-04_part-mag_ME3DEPI_claustrum_mask_dl_left_pt175.nii.gz"


# Prepare command
command = "fslmaths {} ".format(SEG)
command += "-mas {} ".format(MASK)
command += "{}".format(out_file)

# Execute command
subprocess.run(command, shell=True, check=True)



SEG = "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/segmentation/freesurfer/sub-05_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2.nii.gz"
MASK = "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/segmentation/freesurfer/sub-05_claustrum_mask_dl_left_pt175.nii.gz"

out_file = "/mnt/e/PREDICTION/sub-05/sess-01/derivatives/segmentation/freesurfer/sub-05_part-mag_ME3DEPI_claustrum_mask_dl_left_pt175.nii.gz"


# Prepare command
command = "fslmaths {} ".format(SEG)
command += "-mas {} ".format(MASK)
command += "{}".format(out_file)

# Execute command
subprocess.run(command, shell=True, check=True)