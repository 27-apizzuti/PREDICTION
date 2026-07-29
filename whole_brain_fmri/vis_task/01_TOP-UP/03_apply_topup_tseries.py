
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
SUBJ = ["sub-02"]
SESS = [1]
TASK = ['whole_brain']
runs = [1]

for su in SUBJ:
    for iterse, se in enumerate(SESS):
        print("Working on {} sess-{}".format(su, se))
        
        for tas in TASK:
            path_in = os.path.join(STUDY_PATH,  su, 'VASO_fmri', 'sess-0{}'.format(se),'derivatives', 'func', tas, 'moco', 'sess-0{}'.format(se), 'singleRun')
           
            for itrun in runs:
                path_run = os.path.join(path_in, 'run-{}'.format(itrun))
                
                print(path_run)
                PATH_TOPUP = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'func', tas, 'topup')
                PATH_ACQ = os.path.join(STUDY_PATH, 'topup')
                
                INPUT_AP = glob.glob(os.path.join(path_run, '*warped.nii.gz'))[0]
                print(INPUT_AP)

                basename = INPUT_AP.split(os.extsep, 1)[0]
                filename = basename.split("/")[-1]

                nii = nb.load(INPUT_AP)
                niidata = np.asarray(nii.dataobj)


                tvol = np.shape(niidata)[-1]

                # // Apply topup
                # INPUT_AP = outname
                print("Apply topup on {}".format(INPUT_AP))
                TOPUP_RES = os.path.join(PATH_TOPUP, 'topup_results')
                ACQ_AP = os.path.join(PATH_ACQ, "acqparams_AP_{}.txt".format(tvol))
                OUT_AP = os.path.join(path_run, "{}_undist.nii.gz".format(filename))

                command = "applytopup -i {} -a {} --topup={} --inindex=1 --method=jac --interp=spline --verbose --out={} ".format(INPUT_AP, ACQ_AP, TOPUP_RES, OUT_AP)
                subprocess.run(command, shell=True)
