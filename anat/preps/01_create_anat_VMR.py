
"""
Create VMR from NIFTI
"""

import os
import glob

# =============================================================================
STUDY_PATH = "H:\\PREDICTION\\"
SUBJ = ["sub-02"]
SES = [1] # Check and manually enter here which session contains the anat per subject
# sub-01, sub-02, sub-03 --> session 01 // sub-04 --> session 03

for itsu, su in enumerate(SUBJ):
    
    se = SES[itsu]

    PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat')
    NIIS = glob.glob(os.path.join(PATH_IN, '*.nii.gz'))
    print(NIIS)
    PATH_OUT = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat', 'preps')
    
    if not os.path.exists(PATH_OUT):
        os.mkdir(PATH_OUT)

    for nii in NIIS:
        print("Read {}".format(nii))
        basename = nii.split(os.extsep, 1)[0]
        filename = basename.split("\\")[-1]
        print(filename)
        outputname = os.path.join(PATH_OUT, '{}.vmr'.format(filename))
        print("Saving nifti as VMR: {}".format(outputname))

        #// Open nifti as VMR
        docVMR = bv.open(nii)
        docVMR.save_as(outputname)
