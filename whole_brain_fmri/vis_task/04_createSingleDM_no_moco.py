""" Create single-subject design matrix for BrainVoyager GLM """
import os
import numpy as np
import glob

STUDY_PATH = 'H:\\PREDICTION'
SUBJ = ['sub-01', 'sub-02', 'sub-03', 'sub-04']
TASK = ["vis01", "vis02", "vis03"]

for itsu, su in enumerate(SUBJ):

    VMR = glob.glob(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'VMR', '*IIHC_bvbabel_SS_BFC.vmr'))[0]
    print(VMR)
    
    PATH_VTC = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'WB_VTC')

    PATH_GLM = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'GLM1pt8')
    
    if not os.path.isdir(PATH_GLM):
        os.mkdir(PATH_GLM)

    for ta in TASK:

        # // Find protocol file
        if ta == 'vis01':
            se = 'ses-01'

        elif ta == 'vis02':
            se = 'ses-02'
        
        else:
            se = 'ses-03'
        
        print('Creating SDM for {}'.format(ta))
        
        PATH_PROTOCOL = glob.glob(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'Protocols', se, 'Logging', 'CSV', 'PRT_BV_volumes', '*run-07wb*.prt'))[0]

        print(PATH_PROTOCOL)

        # // Find VTC file
        VTC_FILE = glob.glob(os.path.join(PATH_VTC, '*{}*.vtc'.format(ta)))[0]

        # // Create SDM
        docVMR = bv.open(VMR)    
        print('Linking {}'.format(VTC_FILE))

        docVMR.link_vtc(VTC_FILE)
        docVTC = bv.active_document

        nr_volumes = docVTC.n_volumes

        print('Linking protocol file {}'.format(PATH_PROTOCOL))
        docVMR.link_protocol(PATH_PROTOCOL)
        docVMR.clear_run_designmatrix()

        # docVMR.create_run_designmatrix_from_protocol(1, True)

        #// Set predictors
        docVMR.add_predictor("apparent_motion_illusion")
        docVMR.set_predictor_values_from_condition("apparent_motion_illusion", "apparent_motion_illusion", 1)
        docVMR.apply_hrf_to_predictor("apparent_motion_illusion")

        docVMR.add_predictor("apparent_motion_control")
        docVMR.set_predictor_values_from_condition("apparent_motion_control", "apparent_motion_control", 1)
        docVMR.apply_hrf_to_predictor("apparent_motion_control")

        docVMR.add_predictor("kanizsa_illusion")
        docVMR.set_predictor_values_from_condition("kanizsa_illusion", "kanizsa_illusion", 1)
        docVMR.apply_hrf_to_predictor("kanizsa_illusion")

        docVMR.add_predictor("kanizsa_control")
        docVMR.set_predictor_values_from_condition("kanizsa_control", "kanizsa_control", 1)
        docVMR.apply_hrf_to_predictor("kanizsa_control")

        docVMR.add_predictor("watercolor_illusion")
        docVMR.set_predictor_values_from_condition("watercolor_illusion", "watercolor_illusion", 1)
        docVMR.apply_hrf_to_predictor("watercolor_illusion")

        docVMR.add_predictor("watercolor_control")
        docVMR.set_predictor_values_from_condition("watercolor_control", "watercolor_control", 1)
        docVMR.apply_hrf_to_predictor("watercolor_control")
        
        # include constant as last predictor
        docVMR.add_predictor("Constant")
        docVMR.set_predictor_values("Constant", 1, nr_volumes, 1)

        # // Save SDM
        PATH_OUT = os.path.join(PATH_GLM,'SDM')

        if not os.path.isdir(PATH_OUT):
            os.mkdir(PATH_OUT)

        outname = os.path.join(PATH_OUT, '{}_{}.sdm'.format(su, ta))
        docVMR.save_run_designmatrix(outname)
        docVMR.close()

         