
"""
Created on Tue Apr  5 15:28:35 2022
    Create topup input data (nifti)
    Only for phy00 and phy01
@author: apizz

"""

import os
import numpy as np
import nibabel as nb
import glob

STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-01", "sub-02", "sub-03","sub-04"]
SESS = [1, 2, 3]

for su in SUBJ:

    for iterse, se in enumerate(SESS):
        print('Working on {} {} '.format(su, se))
        PATH_NIFTI = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'func', 'whole_brain')
        PATH_TOPUP = os.path.join(STUDY_PATH,  su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'func', 'whole_brain', 'topup')

        if not os.path.exists(PATH_TOPUP):
            os.mkdir(PATH_TOPUP)
    
        NIFTI_AP = glob.glob(os.path.join(PATH_NIFTI, "{}_sess-0{}_task-*_acq-2depimb2_run-01_dir-AP.nii.gz".format(su, se)))[0]
        NIFTI_PA = glob.glob(os.path.join(PATH_NIFTI, "{}_sess-0{}_task-*_acq-2depimb2_run-00_dir-PA.nii.gz".format(su, se)))[0]

        # // Load data
        # AP
        nii_AP = nb.load(NIFTI_AP)
        data_AP = np.asarray(nii_AP.dataobj)
        data_AP = data_AP[..., 0:5]

        outname = os.path.join(PATH_TOPUP, "{}_sess-0{}_AP.nii.gz".format(su, se))
        img = nb.Nifti1Image(data_AP, affine=nii_AP.affine, header=nii_AP.header)
        nb.save(img, outname)

        # PA
        nii_PA = nb.load(NIFTI_PA)
        data_PA = np.asarray(nii_PA.dataobj)
        data_PA = data_PA[..., 0:5]

        outname = os.path.join(PATH_TOPUP, "{}_sess-0{}_PA.nii.gz".format(su, se))
        img = nb.Nifti1Image(data_PA, affine=nii_PA.affine, header=nii_PA.header)
        nb.save(img, outname)

        new_data = np.concatenate((data_AP, data_PA), axis=-1)
        print(np.shape(new_data))

        # // Save
        outname = os.path.join(PATH_TOPUP, "{}_sess-0{}_updown_phase.nii.gz".format(su, se))
        img = nb.Nifti1Image(new_data, affine=nii_AP.affine, header=nii_AP.header)
        nb.save(img, outname)
