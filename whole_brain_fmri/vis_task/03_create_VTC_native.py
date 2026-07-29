"""
# NOTE: Before running this script, create BBR folder with results (all transformation and VMR ref) within FMR folder 

Create VTC in NATIVE space

@author: apizz

"""

import numpy as np
import os
from glob import glob

print("Hello.")

# =============================================================================
STUDY_PATH = "H:\\PREDICTION"
SUBJ = ["sub-01", "sub-02", "sub-03", "sub-04"]
SESS = ["sess-01", "sess-02", "sess-03"]
contr = 'whole_brain'

for itsu, su in enumerate(SUBJ):
    
    for se in SESS:

        VMR = glob(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'VMR', '*IIHC_bvbabel_SS_BFC.vmr'))[0]
        
        PATH_TRX = os.path.join(STUDY_PATH, su, 'VASO_fmri', se, 'derivatives', 'func', '{}'.format(contr), 'BBR')
        PATH_FMR = os.path.join(STUDY_PATH,  su, 'VASO_fmri', se,'derivatives', 'func', '{}'.format(contr), 'moco', se, 'singleRun', 'run-1')

        IA_TRX = glob(os.path.join(PATH_TRX, '*IA.trf*'))[0]
        FA_TRX = glob(os.path.join(PATH_TRX, '*BBR_FA.trf'))[0]
        PATH_OUT = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'WB_VTC')
        
        if not os.path.exists(PATH_OUT):
            os.mkdir(PATH_OUT)

        FMR = glob(os.path.join(PATH_FMR, '*_THPGLMF3c.fmr'))
       
        for file in FMR:   
            
            #// Open VMR
            
            doc_vmr = bv.open(VMR)

            #// Input files
            fmr_file = file
            coreg_fa_trf_file = FA_TRX
            coreg_ia_trf_file = IA_TRX
            
            #// Bounding box option
            BB_XYZ = [21, 218, 35, 301, 39, 220];
            
            doc_vmr.vtc_creation_use_bounding_box = 1;
            doc_vmr.vtc_creation_bounding_box_from_x = BB_XYZ[0]; doc_vmr.vtc_creation_bounding_box_to_x = BB_XYZ[1]; #//coded in bbx as X
            doc_vmr.vtc_creation_bounding_box_from_y = BB_XYZ[2]; doc_vmr.vtc_creation_bounding_box_to_y = BB_XYZ[3]; #//coded in bbx as Y
            doc_vmr.vtc_creation_bounding_box_from_z = BB_XYZ[4]; doc_vmr.vtc_creation_bounding_box_to_z = BB_XYZ[5]; #//coded in bbx as Z

            #// Output name
            basename = file.split(os.extsep, 1)[0]
            outname = basename.split("\\")[-1]
            vtc_file = os.path.join(PATH_OUT, "{}_BBR.vtc".format(outname))
            print('Creating VTC for {}'.format(basename))
            doc_vmr.create_vtc_in_native_space(file, coreg_ia_trf_file, coreg_fa_trf_file, vtc_file, 2, 2)   #//1 codes for trilinear interpolation

            #// 1 means we are using trilinear interpolation (SINC option was crushing)
            #// 2 means we are using sinc interpolation (TODO: Discuss which interpolation has to be used)
