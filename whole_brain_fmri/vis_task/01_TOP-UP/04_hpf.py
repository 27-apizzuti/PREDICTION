# preprocess FMR: highpass ; @author: apizz
# This script was used to preprocess high-res and lo-res functional data acquired with CMRR sequence;

import numpy as np
import os
import glob

print("Hello.")

# =============================================================================
# =============================================================================
STUDY_PATH = "H:\\PREDICTION\\"
SUBJ = ["sub-02", "sub-03", "sub-04"]
SESS = ["sess-01", "sess-02", "sess-03"]
RUNS = [1]
HPF_CUTOFF = 3
CONTRAST = ['whole_brain']
# =============================================================================

for itsu, su in enumerate(SUBJ):
    
    for se in SESS:    
        for contr in CONTRAST:
            for i in RUNS:
                path_run = os.path.join(STUDY_PATH, su, 'VASO_fmri', se, 'derivatives', 'func', '{}'.format(contr), 'moco', se, 'singleRun', 'run-{}'.format(i))
                print(path_run)

                # Read FMR
                FMR_name = glob.glob(os.path.join(path_run, '*_warped_undist.nii.gz'))[0]
                print(FMR_name)
                
                docFMR = bv.open(FMR_name)
                
                # High-pass filtering // 3 as default 
                docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
                docFMR.close()