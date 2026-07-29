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
RUNS = [0, 1, 2, 3, 4, 5]
TASKS = ['vis01', 'vis02', 'vis03']

for co in CONTRAST:
    for su in SUBJ:
        for se in SESS:
            path_in = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives', 'func', co, 'moco', 'sess-{}'.format(se), 'singleRun')
            path_out = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-{}'.format(se), 'derivatives', 'func', co,'FMR')
            if not os.path.exists(path_out):
                os.mkdir(path_out)
            
            # Load reference nifti
            nii = nb.load(glob.glob("/mnt/h/PREDICTION/{}/VASO_fmri/sess-{}/derivatives/func/{}/moco/sess-{}/singleRun/run-0/*_moco.nii.gz".format(su, se, co, se))[0])
            nii_data = np.asarray(nii.dataobj)
            dims = np.shape(nii_data)

            for task in TASKS:

                FILES = []
                new_nifti_AVG = np.zeros([dims[0], dims[1], dims[2], dims[3]]) # // CHECK dims

                # Collect pre-processed time series
                for ru in RUNS:
                    path_ru = os.path.join(path_in, 'run-{}'.format(ru))
                    os.chdir(path_ru)
                  
                    filename = glob.glob('*{}*THPGLMF3c*.fmr'.format(task))
                    if len(filename) == 1:
                        FILES.append(os.path.join(path_ru, filename[0]))
                    
                # Compute the average per type of task within session
                if len(FILES) > 0:

                    print('AVERAGING {} files {}'.format(len(FILES), FILES))
                    
                    for j, FILE in enumerate(FILES):
                        header, datafmr = bvbabel.fmr.read_fmr(FILE, rearrange_data_axes=False)
                        nslices = header['NrOfSlices']
                        nvol = header['NrOfVolumes']
                        resY = header['ResolutionY']
                        resX = header['ResolutionX']
                        datafmr = np.transpose(datafmr, (3, 2, 0, 1))
                        datafmr=datafmr[:, ::-1, :, :]

                        new_nifti_AVG += datafmr

                        TR = header['TR']

                        print('TR: {} ms'.format(TR))

                    # Save averaged time course
                    new_nifti = new_nifti_AVG / len(FILES)

                    print('Save AVERAGE time course nifti')
                    outname_nifti = os.path.join(path_out, '{}_sess-{}_task-{}_acq-{}_AVG_moco_bvbabel_float32_THPGLMF3c.nii.gz'.format(su, se, task, co))
                    img = nb.Nifti1Image(new_nifti, affine=nii.affine, header=nii.header)
                    nb.save(img, outname_nifti)

                    # Save t-mean that will be used as reference
                    outname_nifti = os.path.join(path_out, '{}_sess-{}_task-{}_acq-{}_AVG_moco_bvbabel_float32_THPGLMF3c_TMEAN.nii.gz'.format(su, se, task, co))
                    tmean = np.mean(new_nifti, -1)
                    print('Save T-MEAN AVERAGE time course nifti')

                    img = nb.Nifti1Image(tmean, affine=nii.affine, header=nii.header)
                    nb.save(img, outname_nifti)
