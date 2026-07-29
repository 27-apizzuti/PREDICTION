"""Read BrainVoyager vmr and export nifti."""


import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint


STUDY_PATH = "/mnt/h/PREDICTION"
SUBJ = ["sub-02", "sub-03", "sub-04"]
SES = [1, 1, 3] # anatomy is collected in different session for each subject

for itsu, su in enumerate(SUBJ):

    se = SES[itsu]
    
    print('Converting VMR anatomy for {}'.format(su))
    PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat', 'preps')

    # VMR
    FILENAME = '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC.vmr'.format(su, se)
    FILE = os.path.join(PATH_IN, FILENAME)
    header, data = bvbabel.vmr.read_vmr(FILE)

    # Export nifti
    basename = FILENAME.split(os.extsep, 1)[0]
    outname = os.path.join(PATH_IN, "{}_bvbabel.nii.gz".format(basename))
    img = nb.Nifti1Image(data, affine=np.eye(4))
    nb.save(img, outname)

    # V16
    FILENAME = '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC.v16'.format(su, se)
    FILE = os.path.join(PATH_IN, FILENAME)
    header, data = bvbabel.v16.read_v16(FILE)

    # Export nifti
    basename = FILENAME.split(os.extsep, 1)[0]
    outname = os.path.join(PATH_IN, "{}_v16_bvbabel.nii.gz".format(basename))
    img = nb.Nifti1Image(data, affine=np.eye(4))
    nb.save(img, outname)

print("Finished.")
