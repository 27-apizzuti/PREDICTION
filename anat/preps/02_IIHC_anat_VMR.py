"""
Created on Tue Apr  5 15:28:35 2022
    
    Compute IIHC in BrinVoyager
    
@author: apizz
"""

import os
import glob
# =============================================================================
# NOTE: Before running this script, in BV GUI create denoised UNI images
# > Volumes/Denoise MP2RAGE ..
# =============================================================================
STUDY_PATH = "H:\\PREDICTION\\"
SUBJ = ["sub-04"]
SES = [3] # Check and manually enter here which session contains the anat per subject
# sub-01, sub-02, sub-03 --> session 01 // sub-04 --> session 03

for itsu, su in enumerate(SUBJ):
    se = SES[itsu]
    PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat', 'preps')
    fileVMR = glob.glob(os.path.join(PATH_IN, '*UNI_*denoised*.vmr'))[0]
    basename = fileVMR.split(os.extsep, 1)[0]

    print("Open VMR: {}".format(fileVMR))

    #// Open nifti as VMR
    docVMR = bv.open(fileVMR)
    docVMR.correct_intensity_inhomogeneities_ext(True, 3, 0.25, 0.30, 3)
    docVMR.save_as('{}_IIHC.vmr'.format(basename))
