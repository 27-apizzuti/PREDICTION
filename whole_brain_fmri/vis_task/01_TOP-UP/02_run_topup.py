
"""
Created on Tue Apr  5 15:28:35 2022
    Extract five volumes (topup)
@author: apizz

"""

import os
import numpy as np
import nibabel as nb
import subprocess
import glob

STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-01", "sub-02", "sub-03","sub-04"]
SESS = [1, 2, 3]
PATH_TOPUP_PARAMS = "/mnt/h/PREDICTION/topup"

for su in SUBJ:
    for iterse, se in enumerate(SESS):
        print("Working on {} sess-{}".format(su, se))

        PATH_TOPUP = os.path.join(STUDY_PATH,  su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'func', 'whole_brain', 'topup')

        # // Run topup
        INPUT_FILE = os.path.join(PATH_TOPUP, "{}_sess-0{}_updown_phase.nii.gz".format(su, se))
        PARAMS = os.path.join(PATH_TOPUP_PARAMS, 'acqparams.txt')
        CONFIG = os.path.join(PATH_TOPUP_PARAMS, 'b0_conf.cnf')
        topup_results = os.path.join(PATH_TOPUP, 'topup_results')

        print("Topup is running")
        command = "topup --imain={} --datain={} --config={} --out={}".format(INPUT_FILE, PARAMS, CONFIG, topup_results)
        subprocess.run(command, shell=True)
        print("Topup is computed")

        # // Apply topup
        TOPUP_RES = os.path.join(PATH_TOPUP, 'topup_results')
        INPUT_AP = os.path.join(PATH_TOPUP, "{}_sess-0{}_AP.nii.gz".format(su, se))
        ACQ_AP = os.path.join(PATH_TOPUP_PARAMS, "acqparams_AP.txt")
        OUT_AP = os.path.join(PATH_TOPUP, "{}_sess-0{}_AP_undist.nii.gz".format(su, se))

        command = "applytopup -i {} -a {} --topup={} --inindex=1 --method=jac --interp=spline --verbose --out={} ".format(INPUT_AP, ACQ_AP, TOPUP_RES, OUT_AP)
        subprocess.run(command, shell=True)

        # // Apply topup PA
        INPUT_PA = os.path.join(PATH_TOPUP, "{}_sess-0{}_PA.nii.gz".format(su, se))
        ACQ_PA = os.path.join(PATH_TOPUP_PARAMS, "acqparams_PA.txt")
        OUT_PA = os.path.join(PATH_TOPUP, "{}_sess-0{}_PA_undist.nii.gz".format(su, se))

        command = "applytopup -i {} -a {} --topup={} --inindex=1 --method=jac --interp=spline --verbose --out={} ".format(INPUT_PA, ACQ_PA, TOPUP_RES, OUT_PA)
        subprocess.run(command, shell=True)
