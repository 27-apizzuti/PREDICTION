"""
Created on Wed Aug 22

This script does RIGID motion correction with ANTS.

Run separately for Nulled and Not-nulled

'within run case'

@author: apizz
"""
# Import libraries
import ants
import numpy as np
import nibabel as nb
import os
import glob
import re
import nipype.interfaces.fsl as fsl
import itertools
import pandas as pd
from my_ants_rigid_motion_correction import *
from my_plot_motion import *


print("****Within run motion correction****")

# Define inputs
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ['sub-04']
SESS = ['03']
CONTRAST = ['whole_brain'] # 'BOLD', 'NULLED'

for itersu, su in enumerate(SUBJ):


    for iterse, se in enumerate(SESS):
        for contr in CONTRAST:
            PATH_MOCO = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr, 'moco')
            
            if contr in ['BOLD', 'VASO']:
                PATH_BRAINMASK = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', 'brainmask')
            else:
                PATH_BRAINMASK = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', '{}'.format(contr), 'brainmask')
            
            if not os.path.exists(PATH_MOCO):
                os.mkdir(PATH_MOCO)
            
            PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr)
            print('Working on {} session {}'.format(su, se))

            if not os.path.exists(os.path.join(PATH_MOCO, 'sess-{}'.format(se))):
                os.mkdir(os.path.join(PATH_MOCO, 'sess-{}'.format(se)))
            if not os.path.exists(os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun')):
                os.mkdir(os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun'))

            # // find nifti folder with all the runs ---> ...NIFTI/func/VASO
            os.chdir(PATH_IN)
            RUNS = glob.glob("{}*.nii.gz".format(su))

            def get_run_number(filename):
                match = re.search(r'run-(\d+)', filename)
                return int(match.group(1)) if match else -1

            RUNS = sorted(RUNS, key=get_run_number)

            print(RUNS)

            for iterru, ru in enumerate(RUNS):     # Motion correction within run 
                PATH_OUT = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun', 'run-{}'.format(iterru))
                if not os.path.exists(PATH_OUT):
                    os.mkdir(PATH_OUT)

                print('Loading file: {}...'.format(ru))
                basename = ru.split(os.extsep, 1)[0]
                nii = nb.load(os.path.join(PATH_IN, ru))
                data = nii.get_fdata()

                # // Define input for coregistration

                if se == '01':
                    mask = os.path.join(PATH_BRAINMASK, 'sess_1_mask_afni.nii.gz') # // Remember to MANUALLY change this  //
                elif se == '02':
                    mask = os.path.join(PATH_BRAINMASK, 'sess_2_mask_afni.nii.gz') # // Remember to MANUALLY change this  //
                else:
                    mask = os.path.join(PATH_BRAINMASK, 'sess_3_mask_afni.nii.gz') # // Remember to MANUALLY change this  //
                
                ref = np.mean(data, axis=-1) # // Run AVERAGE
                moving4D = os.path.join(PATH_IN, ru)

                # # Save reference image
                img = nb.Nifti1Image(ref, header=nii.header, affine=nii.affine)
                reference = os.path.join(PATH_OUT, '{}_reference.nii.gz'.format(basename))
                nb.save(img, reference)

                my_ants_rigid_motion_correction(PATH_OUT, mask, reference, moving4D)
                path_csv1 = os.path.join(PATH_OUT, 'motion_traces', '{}_motion.csv'.format(basename))
                my_plot_motion(PATH_OUT, path_csv1)
