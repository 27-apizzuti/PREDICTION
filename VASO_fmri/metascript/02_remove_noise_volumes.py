# Remove noise volumes (N=2) for fmri data

import os
import glob
import shutil
import numpy as np
import nibabel as nb

print("Remove noise volumes at the end of the time course")

# =============================================================================
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-04"]
SESS = ["sess-01"]       # Anat is always session 1
CONTRAST = ["NULLED", "BOLD"]
NORDIC_VOLS = 2 

for su in SUBJ:
    for se in SESS:
        for contr in CONTRAST:
            PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', se, 'derivatives', 'func', contr)

            NII_LIST = glob.glob(os.path.join(PATH_IN, '*.nii.gz'))
            print(NII_LIST)

            for nii_path in NII_LIST:
                nii = nb.load(nii_path) # // We take the header from here
                nii_data = np.asarray(nii.dataobj)

                nvol = np.shape(nii_data)[-1]
                print(nvol)
                new_data = nii_data[:,:,:, 0:nvol-NORDIC_VOLS]

                print('New data dims : {}'.format(np.shape(new_data)))

                # Save 
                print('Save time course nifti')
                img = nb.Nifti1Image(new_data, affine=nii.affine, header=nii.header)
                nb.save(img, nii_path)
