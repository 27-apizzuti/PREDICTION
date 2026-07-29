# Run in BrainVoyager 24.0.0
# High-pass filter
import os
import glob
# =============================================================================
STUDY_PATH = "H:\\PREDICTION\\"
SUBJ = ["sub-04"]
SESS = ["sess-01", "sess-02", "sess-03"]
RUNS = [0, 1, 2, 3, 4, 5]
HPF_CUTOFF = 3
CONTRAST = ['BOLD']
# =============================================================================

for su in SUBJ:
    for se in SESS:
        print('Working on {}'.format(su))
        
        for contr in CONTRAST:
            for i in RUNS:
                path_run = os.path.join(STUDY_PATH, su, 'VASO_fmri', se, 'derivatives', 'func', '{}'.format(contr), 'moco', se, 'singleRun', 'run-{}'.format(i))
                print(path_run)

                # Read FMR
                FMR_name = glob.glob(os.path.join(path_run, '{}_{}_task-*run-0{}_*_bvbabel_float32.fmr'.format(su, se, i+1)))[0]
                print(FMR_name)
                
                docFMR = bv.open(FMR_name)
                
                # High-pass filtering // 3 as default 
                docFMR.filter_temporal_highpass_glm_fourier(HPF_CUTOFF)
                docFMR.close()