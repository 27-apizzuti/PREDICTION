# preprocess FMR: slictime, moco, highpass ; AP
# This script was used to preprocess high-res and lo-res functional data acquired with CMRR sequence;

import numpy as np
import os
import glob

print("Hello.")

# =============================================================================
# STUDY_PATH = "E:\\PREDICTION"
STUDY_PATH = "/mnt/e/PREDICTION"
SUBJ = ["sub-01"]
SESS = ["03"]
TASK = ["bold"]
HPF_CUTOFF = 3

# Parameters
for su in SUBJ:

    for se in SESS:
        path_in = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives', 'func')
        print(path_in)
        for tas in TASK:
            runs = glob.glob("{}/*{}*.gz".format(path_in, tas), recursive=True)
            print(runs)
            
            # // Here refer to the reference volume for the motion correction (indicate the nifti). It should be the first functional run of the session
            MOCO_REF_VOL = os.path.join(path_in, 'derivatives', '{}_sess-03_task-vis01_acq-{}_run-01_dir-RO.nii.gz'.format(su, task))

            for path_run in runs:
                docPathIn = glob.glob(os.path.join(path_run, '*.fmr'))[0]

                #1// Correct Slice Timing
                docFMR = bv.open(docPathIn)
                docFMR.correct_slicetiming_using_timingtable(2) # window. sinc interpolation
                Fnme_newFMR = docFMR.preprocessed_fmr_name
                docFMR.close()

                #2// Motion Correction
                docFMR=bv.open(Fnme_newFMR)
                docFMR.correct_motion_to_run_ext(MOCO_REF_VOL, 0, 2, 1, 100, 1, 1)
                Fnme_newFMR = docFMR.preprocessed_fmr_name
                docFMR.close()

                #3 // High-pass filtering
                docFMR=bv.open(Fnme_newFMR)
                docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
                docFMR.close()
