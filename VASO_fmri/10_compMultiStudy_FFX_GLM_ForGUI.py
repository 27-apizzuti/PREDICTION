"""
Compute multi-study GLM FFX

@author: apizz

"""

import os
from glob import glob
print("Hello!")

# =============================================================================

STUDY_PATH = 'H:\\PREDICTION'
SUBJ = ['sub-02', 'sub-03', 'sub-04']
TASKS = ['vis01', 'vis02', 'vis03']
CONTRAST = 'BOLD'


for itsu, su in enumerate(SUBJ):
    VMR = glob(os.path.join(STUDY_PATH, su, "VASO_fmri", "derivatives", "VMR", "*IIHC_bvbabel_SS_BFC_res2x.vmr"))[0]

    print('Adding VTC and SDM from {}'.format(su))
    doc = bv.open(VMR)
    doc.clear_multistudy_glm_definition()
    print('Creating .MDM for {}'.format(su))

    # // Adding single subject DMs
    PATH_VTC = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'VTC', '2x')
    PATH_SDM = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'GLMpt8', 'SDM')
    
    for ta in TASKS:
        vtc_file = glob(os.path.join(PATH_VTC, '*task-{}*_THPGLMF3c_BBR_res2x.vtc'.format(ta)))[0]
        sdm = glob(os.path.join(PATH_SDM, '*{}.sdm'.format(ta)))[0]
        doc.add_study_and_dm(vtc_file, sdm)

    doc.serial_correlation_correction_level = 2 # 1 -> AR(1), 2 -> AR(2)
    doc.psc_transform_studies = False
    doc.z_transform_studies = False
    doc.z_transform_studies_baseline_only = False
    doc.separate_subject_predictors = False
    doc.separate_study_predictors = False
    doc.save_multistudy_glm_definition_file(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'GLMpt8', '{}_{}_AR2_N-{}_FFX.mdm'.format(su, CONTRAST, len(TASKS))))

print('Save MDM')
