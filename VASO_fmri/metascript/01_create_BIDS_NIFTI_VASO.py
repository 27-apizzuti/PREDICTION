# Rename auxiliary session 1: high-res anatomical scan

import os
import glob
import shutil
import numpy as np

print("Convert NIFTI into BIDS")

# =============================================================================
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-05"] # ,  "sub-03", "sub-04"
SESS = ["03"]       # Anat is always session 1 ,  "01", "01"
# =============================================================================

for su in SUBJ:
    for se in SESS:
        print('Working on {}'.format(su))
        PATH_NII = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'sourcedata')
        PATH_OUT = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives')

        option_file = "{}_VASO_options_bids_nifti.txt".format(su, se)

        # Create output folder
        if not os.path.exists(PATH_OUT):
            os.mkdir(PATH_OUT)

        # =============================================================================

        # Reading Information from .txt file
        info = np.loadtxt(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'sourcedata', option_file), dtype=str, delimiter='\t')
        series = info[1:, 0]
        task = info[1:, 1]
        acq = info[1:, 2]
        dire = info[1:, 3]
        n_run = info[1:, 4]
        part = info[1:, 5]   # destination folder (func or anat)

        # Iterate over the runs
        for ri in range(len(series)):
            series_number = str(int(series[ri]))

            if part[ri] == 'mag': # anatomical data
                PATH_OUT_ANAT = os.path.join(PATH_OUT, 'anat')
                if not os.path.exists(PATH_OUT_ANAT):
                    os.mkdir(PATH_OUT_ANAT)

                if acq[ri] == 'me3depi':
                    print("Acquisition {}, expect 3 echoes".format(acq[ri]))
                    echo_list = sorted(glob.glob(os.path.join(PATH_NII, 'nifti', '*_{}[._]*nii.gz'.format(series_number))))

                    for it, echo in enumerate(echo_list):
                        bids_name = str(su) + "_sess-" + str(se) + "_acq-" + str(acq[ri]) + "_run-" + str(n_run[ri]) + "_dir-" + str(dire[ri]) + "_part-" + str(part[ri]) + "_echo-0" + str(it+1) + ".nii.gz"
                        path_output = os.path.join(PATH_OUT_ANAT, bids_name)
                        print("Rename {} --> {}".format(echo, path_output))
                        shutil.copy2(echo, path_output)
                else:
                    print("Acquisition {}, expect 1 nifti".format(acq[ri]))
                    nii = glob.glob(os.path.join(PATH_NII, 'nifti', '*_{}[._]*nii.gz'.format(series_number)))[0]
                    print(nii[0])
                    bids_name = str(su) + "_sess-" + str(se) + "_anat-" + str(task[ri]) + "_acq-" + str(acq[ri]) + "_run-" + str(n_run[ri]) + "_dir-" + str(dire[ri]) + ".nii.gz"
                    path_output = os.path.join(PATH_OUT_ANAT, bids_name)
                    print("Rename {} --> {}".format(nii, path_output))
                    shutil.copy2(nii, path_output)

            else:     # functional data 
                PATH_OUT_FUNC = os.path.join(PATH_OUT, 'func')
                if not os.path.exists(PATH_OUT_FUNC):
                    os.mkdir(PATH_OUT_FUNC)
                
                print("Acquisition {}, expect 1 nifti".format(acq[ri]))
                nii = glob.glob(os.path.join(PATH_NII, 'nifti', '*_{}[._]*nii.gz'.format(series_number)))[0]
                print(nii)
                bids_name = str(su) + "_sess-" + str(se) + "_task-" + str(task[ri]) + "_acq-" + str(acq[ri]) + "_run-" + str(n_run[ri]) + "_dir-" + str(dire[ri]) + ".nii.gz"
                path_output = os.path.join(PATH_OUT_FUNC, bids_name)
                print("Rename {} --> {}".format(nii, path_output))
                shutil.copy2(nii, path_output)        
