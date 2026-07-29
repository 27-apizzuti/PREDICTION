"""
Created on Mon 29 Aug

Compute average across runs

@author: apizz
"""
# Import libraries
import ants
import numpy as np
import nibabel as nb
import os
import glob

print("****Prepare input for across sessions registration****")

# Define inputs
STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ['sub-01']
SESS = ['01']
CONTRAST = ['BOLD']

RUNS = [0, 1, 2, 3, 4, 5]

for su in SUBJ:
	for se in SESS:
		for co in CONTRAST:

			# Find files to average 
			PATH_MOCO = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', co, 'moco')
			PATH_OUT = os.path.join(STUDY_PATH, su, 'VASO_fMRI', 'sess-{}'.format(se), 'derivatives', 'func', co, 'moco', 'sess-{}'.format(se), 'acrossSess')
			OUTNAME = '{}_sess-{}_{}_Tmeans.nii.gz'.format(su, se, co)

			if not os.path.exists(PATH_OUT):
				os.mkdir(PATH_OUT)
			
			average_nii = np.zeros([226, 224, 24, len(RUNS)])

			for itru, ru in enumerate(RUNS):
				path_reference = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'acrossRuns', 'run-{}'.format(ru))
            	
				if not os.listdir(path_reference):
					print("Folder is empty, this is the global reference")
					path_reference = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'singleRun', 'run-{}'.format(ru))
					nii_file = glob.glob(os.path.join(path_reference, '*_Tmean.nii.gz'))[0]
					nii = nb.load(nii_file) 
					data = np.asarray(nii.dataobj)
					average_nii[..., itru] = data

				else:
					print("Folder is not empty")
					path_reference = os.path.join(PATH_MOCO, 'sess-{}'.format(se), 'acrossRuns', 'run-{}'.format(ru), 'warped')
					nii_file = glob.glob(os.path.join(path_reference, '*warped*.nii.gz'))[0]
					nii = nb.load(nii_file) 
					data = np.asarray(nii.dataobj)
					average_nii[..., itru] = data

			# Compute average
			avg = np.mean(average_nii, axis=-1)
			img = nb.Nifti1Image(avg, affine=nii.affine, header=nii.header)
			nb.save(img, os.path.join(PATH_OUT, OUTNAME))

