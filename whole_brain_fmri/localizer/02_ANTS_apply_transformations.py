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
import re

print("****Apply transformation all at once****")

# Define inputs
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ['sub-02', 'sub-03', 'sub-04']
SESS = ['01', '02', '02'] # , '01', '02', '02'
CONTRAST = ['localizer']

for itersu, su in enumerate(SUBJ):
    se = SESS[itersu]

    for contr in CONTRAST:
      
        PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr, 'moco', 'sess-{}'.format(se), 'singleRun', 'run-0')
        print('Working on {}, {}'.format(su, se))

        os.chdir(os.path.join(PATH_IN, 'orig'))
        VOLS = glob.glob("*")

        # Create output folder
        PATH_OUT = os.path.join(PATH_IN, 'final_warp')
        
        if not os.path.exists(PATH_OUT):
            os.mkdir(PATH_OUT)

        # Extract name information
        basename = VOLS[0].split(os.extsep, 1)[0]
        mod = basename.split('_')
        rootname = str()
        for i, k in enumerate(mod[:-2]):
            if i > 0:
                rootname = '{}_{}'.format(rootname, k)
            else:
                rootname = '{}'.format(k)
        print(rootname)

        # // Input

        path_reference = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', 'whole_brain', 'topup')
        filename = os.path.join(path_reference, '{}_sess-{}_AP_undist_Tmean.nii.gz'.format(su, se))
        ref = os.path.join(path_reference, filename)

        # Find dimensions
        nii = nb.load(ref)
        data = nii.get_fdata()
        dims = np.shape(data)
        warped = np.zeros([dims[0], dims[1], dims[2], len(VOLS)])

        for itervol, vol in enumerate(VOLS):

            # // reference
            reference = ants.image_read(ref)

            # // Input
            # moving (one volume)
            moving = ants.image_read(os.path.join(PATH_IN,  'orig', '{}_vol_{}.nii.gz'.format(rootname, itervol)))
            print(os.path.join(PATH_IN, 'orig', '{}_vol_{}.nii.gz'.format(rootname, itervol)))

            # WITHIN RUN - TRX 1 
            path_trx1 = os.path.join(PATH_IN, 'affine')
            os.chdir(path_trx1)
            filename = glob.glob('*_vol_{}_affine.mat'.format(itervol))
            TRX1 = os.path.join(path_trx1, filename[0])
            print(filename[0])

            # SYN to whole-brain fmri visual task in the same session
            print('SYN TRX for across runs')
            path_trx2 = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives', 'func', 'localizer', 'topup')
            
            TRX2 = os.path.join(path_trx2,  '{}_loc_sess-{}_registered_0GenericAffine.mat'.format(su, se))
            TRX3 = os.path.join(path_trx2, '{}_loc_sess-{}_registered_1Warp.nii.gz'.format(su, se))

            mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=[TRX3, TRX2, TRX1], interpolator='bSpline')
            ants.image_write(mywarpedimage, os.path.join(PATH_OUT, '{}_vol_{}_moco.nii.gz'.format(rootname, itervol)))
            
            nii2 = nb.load(os.path.join(PATH_OUT, '{}_vol_{}_moco.nii.gz'.format(rootname, itervol)))
            mywarp = nii2.get_fdata()
            warped[..., itervol] = mywarp
        
        # Save final warped time series
        img = nb.Nifti1Image(warped, header=nii.header, affine=nii.affine)
        warped_moco = os.path.join(PATH_IN, '{}_moco.nii.gz'.format(rootname))
        nb.save(img, warped_moco)
