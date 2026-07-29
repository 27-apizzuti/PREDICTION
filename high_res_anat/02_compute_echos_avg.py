# Rename auxiliary session 1: high-res anatomical scan

import os
import glob
import shutil
import numpy as np
import nibabel as nb

print("Create echo mean for meso-veins data")

# =============================================================================
STUDY_PATH = "/mnt/e/PREDICTION"
SUBJ = ["sub-01"]
SESS = ["01"]       # Anat is always session 1
RUNS = ["01", "02", "03", "04"]
# =============================================================================

for su in SUBJ:
    for se in SESS:
        
        print('Working on {}'.format(su))
        PATH_NII = os.path.join(STUDY_PATH, su, 'sess-{}'.format(se), 'derivatives')
        PATH_OUT = os.path.join(STUDY_PATH, su, 'sess-{}'.format(se), 'derivatives', 'meso_veins')

        # Create output folder
        if not os.path.exists(PATH_OUT):
            os.mkdir(PATH_OUT)
        

        # ============ Load 3 echos, compute average ============
        
        # Iterate over the runs
        for ru in RUNS:
            echo_list = sorted(glob.glob(os.path.join(PATH_NII, "{}_sess-{}_acq-me3depi_run-{}_*part-mag*".format(su, se, ru))))
            print(echo_list)

            for it, echo in enumerate(echo_list): 
                
                print("Load {}".format(echo))

                nii = nb.load(echo)
                nii_data = np.asarray(nii.dataobj)

                if it == 0:
                    print("First echo")
                    dims = np.shape(nii_data)
                    new_data = np.zeros([dims[0], dims[1], dims[2], len(echo_list)])
                new_data[..., it] = nii_data
            # Compute average
            avg_data = np.mean(new_data, -1)

            print("Save")
            temp = echo.split(os.extsep, 1)[0]
            temp = temp.split("/")[-1]
            basename = temp.split("_")[:-1]
            outname = os.path.join(PATH_OUT, "{}_{}_{}_{}_{}_{}_echo-mean.nii.gz".format(basename[0], basename[1], basename[2], basename[3], basename[4],basename[5]))
            print(outname)
            img = nb.Nifti1Image(avg_data, affine=nii.affine, header=nii.header)
            nb.save(img, outname)




           