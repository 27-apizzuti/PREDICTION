"""Read BrainVoyager FMR file format and create nifti"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import glob
# =============================================================================
SUBJ = ['sub-04']
STUDY_PATH = '/mnt/h/PREDICTION'
SESS = ['01', '02', '03']
CONTRAST = ['BOLD']
TASKS = ['vis01', 'vis02', 'vis03']

for co in CONTRAST:
    for su in SUBJ:
        
        # Load reference nifti
        nii = nb.load(glob.glob("/mnt/h/PREDICTION/{}/VASO_fmri/sess-01/derivatives/func/{}/moco/sess-01/singleRun/run-0/*_moco.nii.gz".format(su, co))[0])
        nii_data = np.asarray(nii.dataobj)
        dims = np.shape(nii_data)

        path_out = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives')
        if not os.path.exists(path_out):
            os.mkdir(path_out)

        path_out = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'FMR')
        if not os.path.exists(path_out):
            os.mkdir(path_out)

        for task in TASKS:

            FILES = []
            new_nifti_AVG = np.zeros([dims[0], dims[1], dims[2], dims[3]]) # // CHECK dims

            for se in SESS:
                
                path_in = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives', 'func', co, 'FMR')
                os.chdir(path_in)
                print(path_in)  
                filename = glob.glob('*{}*THPGLMF3c.nii.gz'.format(task))
                if len(filename) == 1:
                    FILES.append(os.path.join(path_in, filename[0]))
                print(FILES)        
            
            # Compute the average per type of task within session
            if len(FILES) > 1:

                print('AVERAGING {} files {}'.format(len(FILES), FILES))
                
                for j, FILE in enumerate(FILES):
                    
                    nii = nb.load(FILE)
                    datafmr = np.asarray(nii.dataobj)

                    new_nifti_AVG += datafmr

                # Save averaged time course
                new_nifti = new_nifti_AVG / len(FILES)

                print('Save AVERAGE time course nifti')
                outname_nifti = os.path.join(path_out, '{}_task-{}_acq-{}_AVG_moco_bvbabel_float32_THPGLMF3c.nii.gz'.format(su, task, co))
                img = nb.Nifti1Image(new_nifti, affine=nii.affine, header=nii.header)
                nb.save(img, outname_nifti)

                # Save t-mean that will be used as reference
                outname_nifti = os.path.join(path_out, '{}_task-{}_acq-{}_AVG_moco_bvbabel_float32_THPGLMF3c_TMEAN.nii.gz'.format(su, task, co))
                tmean = np.mean(new_nifti, -1)
                print('Save T-MEAN AVERAGE time course nifti')

                img = nb.Nifti1Image(tmean, affine=nii.affine, header=nii.header)
                nb.save(img, outname_nifti)