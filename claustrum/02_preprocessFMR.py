# preprocess FMR: slictime, moco, highpass ; AP
# This script was used to preprocess high-res and lo-res functional data acquired with CMRR sequence;

import numpy as np
import os
import glob

print("Hello.")

# =============================================================================
STUDY_PATH = "F:\\SUB01_FCLAUSTRUM"
SUBJ = ["sub-01"]
SESS = [1]
TASK = ["audvis"]
RUNS = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Parameters
for su in SUBJ:

    for se in SESS:
        PATH_FMR = os.path.join(STUDY_PATH, 'sess-0{}'.format(se), 'derivatives', 'func', 'fmri')
        path_in = PATH_FMR

        for tas in TASK:

            # // Here refer to the reference volume for the motion correction (indicate the nifti). It should be the first functional run of the session
            MOCO_REF_VOL = os.path.join(PATH_FMR, '{}_sess-01_acq-cmrr2depi_run-01_dir-AP_part-mag.fmr'.format(su))
            print(MOCO_REF_VOL)

            for ru in RUNS:
                docPathIn = os.path.join(PATH_FMR, '{}_sess-01_acq-cmrr2depi_run-0{}_dir-AP_part-mag_SCCAI.fmr'.format(su, ru))

                #1// Correct Slice Timing
                #docFMR = bv.open(docPathIn)
                #docFMR.correct_slicetiming(2, 1, 2) # ascending-interlieved; cubic interpolation; MB=2
                #Fnme_newFMR = docFMR.preprocessed_fmr_name
                #docFMR.close()

                #2// Motion Correction
                docFMR=bv.open(docPathIn)
                docFMR.correct_motion_to_run_ext(MOCO_REF_VOL, 0, 2, 1, 100, 1, 1)
                Fnme_newFMR = docFMR.preprocessed_fmr_name
                docFMR.close()

                # #3 // High-pass filtering
                # docFMR=bv.open(Fnme_newFMR)
                # docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
                # docFMR.close()
