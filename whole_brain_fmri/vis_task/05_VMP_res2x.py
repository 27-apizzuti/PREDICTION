"""Read BrainVoyager vmr and export nifti."""

import os
import numpy as np
import nibabel as nb
import bvbabel
import pprint
from scipy import ndimage

STUDY_PATH = '/mnt/h/PREDICTION'
SUBJ = ["sub-04" ] # ,

for itsu, su in enumerate(SUBJ):

	FILE_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'GLM1pt8', '{}_maps_for_voi.vmp'.format(su))
	
	#// Reference VMR
	header, data = bvbabel.vmp.read_vmp(FILE_IN)
	print(np.shape(data))
	# pprint.pprint(header)

	header['DimX'] = header['DimX']*2
	header['DimY'] = header['DimY']*2
	header['DimZ'] = header['DimZ']*2

	header['XStart'] = header['XStart']*2
	header['YStart'] = header['YStart']*2
	header['ZStart'] = header['ZStart']*2
	header['XEnd'] = header['XEnd']*2
	header['YEnd'] = header['YEnd']*2
	header['ZEnd'] = header['ZEnd']*2

	header['Resolution'] = 2
	nmap = np.shape(data)[-1]
	result = np.zeros([np.shape(data)[0]*2, np.shape(data)[1]*2, np.shape(data)[2]*2, nmap])
	
	for itmap in range(0, nmap):
		
		print('Map {}'.format(itmap))

		result[..., itmap] = ndimage.zoom(data[..., itmap], 2)
	
	pprint.pprint(header)

	FILE_OUT = FILE_IN = os.path.join(STUDY_PATH, su, 'VASO_fmri', 'derivatives', 'GLM1pt8', '{}_maps_for_voi_2x.vmp'.format(su))
	bvbabel.vmp.write_vmp(FILE_OUT, header, result)
