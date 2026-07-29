"""
Created on Wed Aug 22

This script does RIGID motion correction with ANTS.

Run separately for Nulled and Not-nulled
'across runs'

NB: Remember to insert the inputs correctly

@author: apizz
"""
# Import libraries
import ants
import numpy as np
import nibabel as nb
import os
import re
import glob
import nipype.interfaces.fsl as fsl
import itertools
from my_ants_rigid_motion_correction import *
from my_plot_motion import *
import pandas as pd

print("****Across runs motion correction****")

# Define inputs
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ['sub-04']
CONTRAST = ['BOLD']
SESS = ['01', '02', '03']
GLOB_REF = ['0']   # insert the folder number from sess-X/singleRun that refers to the global reference 
# ------------------------------
for itersu, su in enumerate(SUBJ):
    for iterse, se in enumerate(SESS):
        for contr in CONTRAST:
            PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr)

            PATH_MOCO = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr, 'moco')

            if not os.path.exists(PATH_MOCO):
                os.mkdir(PATH_MOCO)
                os.mkdir(os.path.join(PATH_MOCO, 'sess-{}'.format(se)))
            if not os.path.exists(os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'acrossRuns')):
                os.mkdir(os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'acrossRuns'))


            # // find nifti folder with all the runs 
            os.chdir(PATH_IN)
            RUNS = glob.glob("{}*.nii.gz".format(su))

            def get_run_number(filename):
                match = re.search(r'run-(\d+)', filename)
                return int(match.group(1)) if match else -1

            RUNS = sorted(RUNS, key=get_run_number)

            print(RUNS)

            # Prepare Global Reference (interim): first run, first session
            # // Check carefully here
            path_reference = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun', 'run-{}'.format(GLOB_REF[itersu]))
            filename = glob.glob(os.path.join(path_reference, '{}*_warped.nii.gz'.format(su)))[0]

            # Load time series and create t-mean
            nii = nb.load(os.path.join(path_reference, filename))
            data = nii.get_fdata()
            data_mean = np.mean(data, axis=-1)

            print("  Saving T-mean Nifti...")
            basename, ext = filename.split(os.extsep, 1)
            OUTNAME_REF = '{}_Tmean.nii.gz'.format(basename)
            img = nb.Nifti1Image(data_mean, affine=nii.affine, header=nii.header)
            img.header.set_data_dtype(np.float32)
            nb.save(img, os.path.join(path_reference, OUTNAME_REF))

            for iterru, ru in enumerate(RUNS):     

                # Define Path_out (input) where folder structure will be created
                PATH_OUT = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'acrossRuns', 'run-{}'.format(iterru))

                if not os.path.exists(PATH_OUT):
                    os.mkdir(PATH_OUT)

                # Define Global Reference (input)
                reference = os.path.join(path_reference, OUTNAME_REF)
                
                # Define mask (input)
                if se == '01':
                    mask = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', 'brainmask', 'sess_1_mask_afni.nii.gz') # // Remember to MANUALLY change this  //
                elif se == '02':
                    mask = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', 'brainmask', 'sess_2_mask_afni.nii.gz') # // Remember to MANUALLY change this  //
                else:
                    mask = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', 'brainmask', 'sess_3_mask_afni.nii.gz') # // Remember to MANUALLY change this  //

                # Define Moving (input)
                PATH_MOV = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun', 'run-{}'.format(iterru))
                os.chdir(PATH_MOV)
                mov_file = glob.glob("*_warped.nii.gz")[0]
                nii = nb.load(os.path.join(PATH_MOV, mov_file))
                data = nii.get_fdata()
                data_mean = np.mean(data, axis=-1)

                # Compute t-mean for moving
                print("  Saving T-mean Nifti...")
                basename, ext = mov_file.split(os.extsep, 1)
                OUTNAME = '{}_Tmean.nii.gz'.format(basename)
                img = nb.Nifti1Image(data_mean, affine=nii.affine, header=nii.header)
                img.header.set_data_dtype(np.float32)
                nb.save(img, os.path.join(PATH_MOV, OUTNAME))

                # Use mean image as moving image
                print(os.path.join(PATH_MOV, OUTNAME))
                moving4D = os.path.join(PATH_MOV, OUTNAME)

                if (moving4D ==  reference):
                    print('Registration not needed.')
                else:
                    print('Here registration from {} to {}'.format(moving4D, reference))

                    # // Run co-registration // Actually using SyN here
                    my_ants_rigid_motion_correction(PATH_OUT, mask, reference, moving4D)
