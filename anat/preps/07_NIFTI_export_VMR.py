"""Read BrainVoyager vmr and export nifti."""

import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint
from scipy import ndimage

STUDY_PATH = '/mnt/h/PREDICTION'
SUBJ = ["sub-01", "sub-02",  "sub-03", "sub-04" ] # ,
SES = [1, 1, 1, 3]

for itsu, su in enumerate(SUBJ):
	se = SES[itsu]

	PATH_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'sess-0{}'.format(se), 'derivatives', 'anat')
	OUT_PATH = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'VMR')
	
	if not os.path.exists(OUT_PATH):
		os.mkdir(OUT_PATH)

	#// Reference VMR
	REF_VMR = os.path.join(PATH_IN, 'preps', '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC.vmr'.format(su, se, se))
	header, data = bvbabel.vmr.read_vmr(REF_VMR)
	print('Converting NIFTI to VMR')

	# Load nifti to convert
	FILENAME = '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_bvbabel_BFC_SSbet_BFC.nii.gz'.format(su, se)   # !!! CHOOSE THE BEST OUTPUT between AFNI or FSLBET for skull-stripping
	nii =  nb.load(os.path.join(PATH_IN, 'brainmask', FILENAME))
	datanii = np.asarray(nii.dataobj)

	# Save new vmr
	outname = os.path.join(OUT_PATH, '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_bvbabel_SS_BFC.vmr'.format(su, se))
	bvbabel.vmr.write_vmr(outname, header, datanii)

	# Bring VMR to double resolution // it wll be useful for tissue segmentation
	# // Make the VMR double resolution (0.35 iso mm)
	header, data = bvbabel.vmr.read_vmr(outname)
	result = ndimage.zoom(data, 2)

	header['FramingCubeDim'] = header['FramingCubeDim']*2
	header['DimX'] = header['DimX']*2
	header['DimY'] = header['DimY']*2
	header['DimZ'] = header['DimZ']*2
	header['VoxelSizeX'] = header['VoxelSizeX'] / 2
	header['VoxelSizeY'] = header['VoxelSizeY'] / 2
	header['VoxelSizeZ'] = header['VoxelSizeZ'] / 2

	pprint.pprint(header)

	FILE_OUT = os.path.join(OUT_PATH, '{}_sess-0{}_anat-mp2rage_acq-uni_run-01_dir-sag_denoised_IIHC_bvbabel_SS_BFC_res2x.vmr'.format(su, se))
	bvbabel.vmr.write_vmr(FILE_OUT, header, result)
