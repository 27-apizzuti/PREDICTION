
"""
Read nifti in BrainVoyager and create FMR

@author: apizz

"""
import os
import glob
# =============================================================================
STUDY_PATH = "H:\\PREDICTION\\"
SUBJ = ["sub-04"]

# =============================================================================
for su in SUBJ:
    print('Working on {}'.format(su))

    NIFTI_PATH =  os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'FMR')
    NII_LIST = glob.glob(os.path.join(NIFTI_PATH, '*_THPGLMF3c.nii.gz'))

    for nii in NII_LIST:
        docFMR = bv.open(nii)
        docFMR.close()