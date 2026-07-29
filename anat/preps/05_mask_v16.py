"""Read BrainVoyager vmr and export nifti."""


import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint
import subprocess

STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-01", "sub-02", "sub-03", "sub-04"]
SES = [1, 1, 1, 3]

for itsu, su in enumerate(SUBJ):

    se = SES[itsu]

    print('Working on {}'.format(su))
    PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat')

    PATH_OUT = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat', 'brainmask')
    if not os.path.exists(PATH_OUT):
        os.mkdir(PATH_OUT)

    FILE1 = os.path.join(PATH_IN, 'preps', '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_v16_bvbabel.nii.gz'.format(su, se))
    OUT1 = os.path.join(PATH_OUT, '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_v16_bvbabel_BFC_SSbet.nii.gz'.format(su, se))
    
    #//2. Apply brainmask
    print('Apply brainmask')
    OUTBET = os.path.join(PATH_OUT, '{}_sess-0{}_mask_bet_mask.nii.gz'.format(su, se))
    command = "fslmaths {} -mas {} {} ".format(FILE1, OUTBET, OUT1)
    subprocess.run(command, shell=True)

    #//3 Correct for inhomogeneities
    print('Running N4BiasFieldCorrection for brainmasked UNI')

    OUT2 = os.path.join(PATH_OUT, '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_v16_bvbabel_BFC_SSbet_BFC.nii.gz'.format(su, se))

    command = "N4BiasFieldCorrection -i {} ".format(OUT1)
    command += "-o {} ".format(OUT2)
    subprocess.run(command, shell=True)

print("Finished.")
