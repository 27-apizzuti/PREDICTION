"""Read BrainVoyager FMR file format and create nifti"""

import os
import numpy as np
import nibabel as nb
import bvbabel
import glob

# =============================================================================
# Cast BOLD and NULLED into int16
# BOLD = "/mnt/e/VASO_TEST-01_23052025/nifti/sub-01_acq-bold_run-AVERAGE_dir-RO_3DMCTS_THPGLMF3c.nii.gz"
# NULLED = "/mnt/e/VASO_TEST-01_23052025/nifti/sub-01_acq-nulled_run-AVERAGE_dir-RO_3DMCTS_THPGLMF3c.nii.gz"

# nii = nii.load(BOLD)
# databold = np.asarray(nii.dataobj)

# nii = nii.load(NULLED)
# datanulled = np.asarray(nii.dataobj)

# databold = databold.astype(np.int16)
# datanulled = datanulled.astype(np.int16)

# print('Save BOLD time course nifti')
# img = nb.Nifti1Image(databold, affine=nii.affine, header=nii.header)
# img.set_data_dtype(np.int16)
# nb.save(img, "/mnt/e/VASO_TEST-01_23052025/nifti/BOLD.nii.gz")

# print('Save VASO time course nifti')
# img = nb.Nifti1Image(datanulled, affine=nii.affine, header=nii.header)
# img.set_data_dtype(np.int16)
# nb.save(img, "/mnt/e/VASO_TEST-01_23052025/nifti/NULLED.nii.gz")

# 

# -----------------------------------------------------------------------------
VASO = "/mnt/e/VASO_TEST-01_23052025/nifti/processing/VASO_LN.nii"
print('Read {}'.format(VASO))
nii = nb.load(VASO)
data = np.asarray(nii.dataobj)

data = data * 10000    
# Create FMR
dims = data.shape
voxdims = [nii.header["pixdim"][1],
               nii.header["pixdim"][2],
               nii.header["pixdim"][3]]
TR = 3688    # ms

fmr_header, _ = bvbabel.fmr.create_fmr()

# Update headers
fmr_header["NrOfVolumes"] = dims[3]
fmr_header["NrOfSlices"] = dims[2]
fmr_header["NrOfSkippedVolumes"] = 0
fmr_header["Prefix"] = "bvbabel"
fmr_header["DataType"] = 2  # 1: 2-byte int; 2: 4-byte float 
fmr_header["TR"] = TR
fmr_header["InterSliceTime"] = 1  # << Not written in some niftis
fmr_header["TimeResolutionVerified"] = 1
fmr_header["TE"] = 10  # << Not written in some niftis
fmr_header["SliceAcquisitionOrder"] = 5  # << Not written in some niftis
fmr_header["ResolutionX"] = dims[0]
fmr_header["ResolutionY"] = dims[1]
fmr_header["ImageIndex"] = 0
fmr_header["LayoutNColumns"] = int(np.floor(np.sqrt(fmr_header["NrOfSlices"])))
fmr_header["LayoutNRows"] = int(np.ceil(np.sqrt(fmr_header["NrOfSlices"])))
fmr_header["InplaneResolutionX"] = voxdims[0]
fmr_header["InplaneResolutionY"] = voxdims[1]
fmr_header["SliceThickness"] = voxdims[2]
fmr_header["SliceGap"] = 0

print("\n" + "="*79 + "\nFMR HEADER\n" + "="*79)
# pprint.pprint(fmr_header)

# Save

bvbabel.fmr.write_fmr("/mnt/e/VASO_TEST-01_23052025/nifti/processing/VASO_LN.fmr", fmr_header, data)



print("Finished.")
