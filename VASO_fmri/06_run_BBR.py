"""BBR in BrainVoyager
@author: apizz """

import os
import numpy as np
import glob

#// Set input
STUDY_PATH = "H:\\PREDICTION"
SUBJ = ["sub-04"]

for itsu, su in enumerate(SUBJ):
        PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'FMR')
        fmr_file = glob.glob(os.path.join(PATH_IN, '*vis01*THP*.fmr'))[0]
        print(fmr_file)
        vmr_file = glob.glob(os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'VMR', '*IIHC_bvbabel_SS_BFC.vmr'))[0]
        print(vmr_file)
        print("Run BBR on {} using anat ".format(fmr_file))
        
        # // Run BBR
        doc_vmr = bv.open(vmr_file)
        doc_vmr = bv.active_document
        doc_vmr.coregister_fmr_to_vmr_using_bbr(fmr_file)

print("Finished.")
