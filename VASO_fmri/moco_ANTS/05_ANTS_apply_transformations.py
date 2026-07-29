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
SUBJ = ['sub-04']
SESS = ['01']
CONTRAST = ['BOLD']
GLOB_SES = ['03'] # Per subject, global session used to align everything

for itersu, su in enumerate(SUBJ):
    for iterse, se in enumerate(SESS):

        for contr in CONTRAST:
          
            PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', contr, 'moco')

            if se != GLOB_SES[itersu]:
                print('This is NOT the reference session')
                path_syn = os.path.join(PATH_IN, 'sess-{}'.format(se), 'acrossSess')
                TRX_syn1 = os.path.join(path_syn, '{}_{}_sess-{}_registered_0GenericAffine.mat'.format(su,contr, se))
                TRX_syn2 = os.path.join(path_syn, '{}_{}_sess-{}_registered_1Warp.nii.gz'.format(su,contr, se))
            else:
                print('This is the reference session')
                TRX_syn1 = os.path.join('/mnt/h/PREDICTION/moco_identity.txt')
                TRX_syn2 = os.path.join('/mnt/h/PREDICTION/moco_identity.txt')

            os.chdir(os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun'))
            RUNS = glob.glob("*")

            def get_run_number(filename):
                match = re.search(r'run-(\d+)', filename)
                return int(match.group(1)) if match else -1

            RUNS = sorted(RUNS, key=get_run_number)

            print(RUNS)

            for iterru , ru in enumerate(RUNS):
                ru = ru
                print('Working on {}, {}, {}'.format(su, se, ru))

                os.chdir(os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun', ru, 'orig'))
                VOLS = glob.glob("*")

                # Create output folder
                PATH_OUT = os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun', ru, 'final_warp')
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
                path_reference = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(GLOB_SES[itersu]), 'derivatives', 'func', contr, 'moco', 'sess-{}'.format(GLOB_SES[itersu]), 'acrossSess')
                filename = glob.glob(os.path.join(path_reference, '{}_*Tmeans.nii.gz'.format(su)))[0]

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
                    moving = ants.image_read(os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun', ru, 'orig', '{}_vol_{}.nii.gz'.format(rootname, itervol)))
                    print(os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun', ru, 'orig', '{}_vol_{}.nii.gz'.format(rootname, itervol)))

                    # WITHIN RUN - TRX 1 
                    path_trx1 = os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun',  ru, 'affine')
                    os.chdir(path_trx1)
                    filename = glob.glob('*_vol_{}_affine.mat'.format(itervol))
                    TRX1 = os.path.join(path_trx1, filename[0])
                    print(filename[0])

                    if not os.listdir(os.path.join(PATH_IN, 'sess-{}'.format(se), 'acrossRuns', ru)):   # Only within-run 
                        TRX2 = os.path.join('/mnt/h/PREDICTION/moco_identity.txt')
                        TRX3 = os.path.join('/mnt/h/PREDICTION/moco_identity.txt')
                    else:
                        # WITHIN (Affine) + ACROSS RUNS (It can be SyN as well)
                        print('Apply within + across runs')
                        path_trx2 = os.path.join(PATH_IN, 'sess-{}'.format(se), 'acrossRuns', ru, 'affine')
                        
                        print(path_trx2)
                        
                        if not os.path.exists(os.path.join(path_trx2, 'Syn')):
                            print('Affine TRX for across runs')
                            TRX2 = os.path.join(path_trx2, '0GenericAffine.mat')
                            TRX3 = os.path.join('/mnt/h/PREDICTION/moco_identity.txt')
                        else:
                            print('SYN TRX for across runs')
                            TRX2 = os.path.join(path_trx2, 'Syn', '{}_{}_run-{}_registered_0GenericAffine.mat'.format(su,contr, ru))
                            TRX3 = os.path.join(path_trx2, 'Syn', '{}_{}_run-{}_registered_1Warp.nii.gz'.format(su,contr, ru))

                    # // Apply multiple transformation matrices
                    if itervol == 0:
                        print('CHECK TRX: {} {} {} {} {}'.format(TRX_syn2, TRX_syn1, TRX3, TRX2, TRX1))

                    mywarpedimage = ants.apply_transforms(fixed=reference, moving=moving, transformlist=[TRX_syn2, TRX_syn1, TRX3, TRX2, TRX1], interpolator='bSpline')
                    ants.image_write(mywarpedimage, os.path.join(PATH_OUT, '{}_vol_{}_moco.nii.gz'.format(rootname, itervol)))
                    
                    nii2 = nb.load(os.path.join(PATH_OUT, '{}_vol_{}_moco.nii.gz'.format(rootname, itervol)))
                    mywarp = nii2.get_fdata()
                    warped[..., itervol] = mywarp
                
                # Save final warped time series
                img = nb.Nifti1Image(warped, header=nii.header, affine=nii.affine)
                warped_moco = os.path.join(PATH_IN, 'sess-{}'.format(se), 'singleRun', ru, '{}_moco.nii.gz'.format(rootname))
                nb.save(img, warped_moco)
