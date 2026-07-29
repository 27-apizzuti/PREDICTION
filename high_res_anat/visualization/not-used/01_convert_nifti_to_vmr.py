"""Read Nifti write BrainVoyager VMR and V16 (anatomical image) files."""

import os
import bvbabel
import nibabel as nb
import numpy as np
import pprint
import shutil

FILE = "/mnt/h/PREDICTION/sub-01/sess-01/derivatives/segmentation/freesurfer/surface_brainvoyager/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2_n4_brainmasked.nii.gz"
GM_MASK = "/mnt/h/PREDICTION/sub-01/sess-01/derivatives/segmentation/freesurfer/surface_brainvoyager/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2_n4_brainmasked.nii.gz"
PERC_MIN = 1
PERC_MAX = 99
SUFFIX = "bvbabel"

# =============================================================================
# Load Nifti
nii = nb.load(FILE)
nii_orig = np.nan_to_num(nii.get_fdata(), nan=0.)

# nii_orig[nii_orig==1] = 0
# nii_orig[nii_orig==3] = 150
# nii_orig[nii_orig==2] = 100

# # Load Mask
nii_mask = nb.load(GM_MASK)
mask = np.asarray(nii_mask.dataobj)
mask.astype(np.uint8)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
nii_orig = nii_orig[::-1, :, :]

# Cubic bounding box is needed bir BV to visualize the VMP
dims = nii_orig.shape
dims_max = np.max(dims)
nii_data = np.zeros([dims_max, dims_max, dims_max])
dxs = (dims_max - dims[0]) // 2
dys = (dims_max - dims[1]) // 2
dzs = (dims_max - dims[2]) // 2
dxe = dxs + dims[0]
dye = dys + dims[1]
dze = dzs + dims[2]
nii_data[dxs:dxe, dys:dye, dzs:dze] = nii_orig
nii_orig = None

# nii_data_mask = np.zeros([dims_max, dims_max, dims_max])
# nii_data_mask[dxs:dxe, dys:dye, dzs:dze] = mask
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

dims = nii_data.shape
voxdims = [nii.header["pixdim"][1],
           nii.header["pixdim"][2],
           nii.header["pixdim"][3]]

print("\n" + "="*79 + "\nNIFTI HEADER\n" + "="*79)
print(nii.header)

# -----------------------------------------------------------------------------
# Create V16
v16_header, v16_data = bvbabel.v16.create_v16()

# Create V16 data (type cast nifti data to uint16 after range normalization)
v16_data = np.copy(nii_data)
thr_min, thr_max = np.percentile(v16_data[v16_data != 0], [0, 100])
print(thr_min)
print(thr_max)
v16_data[v16_data > thr_max] = thr_max
v16_data[v16_data < thr_min] = thr_min
v16_data = v16_data - thr_min
v16_data = v16_data / (thr_max - thr_min) * 65535
v16_data = np.asarray(v16_data, dtype=np.ushort)

# Update V16 headers
v16_header["DimX"] = dims[1]  # nii.header["dim"][2]
v16_header["DimY"] = dims[2]  # nii.header["dim"][3]
v16_header["DimZ"] = dims[0]  # nii.header["dim"][1]

print("\n" + "="*79 + "\nV16 HEADER\n" + "="*79)
pprint.pprint(v16_header)

# Save V16
basename = FILE.split(os.extsep, 1)[0]
outname_v16 = "{}_{}.v16".format(basename, SUFFIX)
bvbabel.v16.write_v16(outname_v16, v16_header, v16_data)

# -----------------------------------------------------------------------------
# Determine clip range
# temp = nii_data[nii_data_mask == 3]
temp =nii_data
# print(np.unique(temp))

thr_min, thr_max = np.percentile(temp, [0, 100])

# print(thr_min)
# print(thr_max)

# Create VMR
vmr_header, vmr_data = bvbabel.vmr.create_vmr()

# Update VMR data (type cast nifti data to uint8 after range normalization)
vmr_data = np.copy(nii_data)
thr_min = int(thr_min / 100) * 100  # round
thr_max = int(thr_max / 100) * 100  # round

print(thr_min)
print(thr_max)

vmr_data[vmr_data > thr_max] = thr_max
vmr_data[vmr_data < thr_min] = thr_min
vmr_data = vmr_data - thr_min
vmr_data = vmr_data / (thr_max - thr_min) * 225  # Special BV range
vmr_data = np.asarray(vmr_data, dtype=np.ubyte)

# Update VMR headers
vmr_header["ColDirX"] = 0.0
vmr_header["ColDirY"] = 0.0
vmr_header["ColDirZ"] = 0.0
vmr_header["CoordinateSystem"] = 0
vmr_header["DimX"] = dims[1]  # nii.header["dim"][2]
vmr_header["DimY"] = dims[2]  # nii.header["dim"][3]
vmr_header["DimZ"] = dims[0]  # nii.header["dim"][1]
vmr_header["File version"] = 4
vmr_header["FoVCols"] = 0.0
vmr_header["FoVRows"] = 0.0
vmr_header["FramingCubeDim"] = np.max(nii_data.shape)
vmr_header["GapThickness"] = 0.0
vmr_header["LeftRightConvention"] = 1
vmr_header["NCols"] = 0
vmr_header["NRows"] = 0
vmr_header["NrOfPastSpatialTransformations"] = 0  # List here is for affine
vmr_header["OffsetX"] = 0
vmr_header["OffsetY"] = 0
vmr_header["OffsetZ"] = 0
vmr_header["PosInfosVerified"] = 1
vmr_header["ReferenceSpaceVMR"] = 0
vmr_header["RowDirX"] = 0.0
vmr_header["RowDirY"] = 0.0
vmr_header["RowDirZ"] = 0.0
vmr_header["Slice1CenterX"] = 0.0
vmr_header["Slice1CenterY"] = 0.0
vmr_header["Slice1CenterZ"] = 0.0
vmr_header["SliceNCenterX"] = 0.0
vmr_header["SliceNCenterY"] = 0.0
vmr_header["SliceNCenterZ"] = 0.0
vmr_header["SliceThickness"] = 0.0
vmr_header["VMROrigV16MaxValue"] = int(np.max(v16_data))
vmr_header["VMROrigV16MeanValue"] = int(np.mean(v16_data))
vmr_header["VMROrigV16MinValue"] = int(np.min(v16_data))
vmr_header["VoxelResolutionInTALmm"] = 1
vmr_header["VoxelResolutionVerified"] = 1
vmr_header["VoxelSizeX"] = voxdims[0]
vmr_header["VoxelSizeY"] = voxdims[1]
vmr_header["VoxelSizeZ"] = voxdims[2]

print("\n" + "="*79 + "\nVMR HEADER\n" + "="*79)
pprint.pprint(vmr_header)

# Save VMR
outname_vmr = "{}_{}_min-{}_max-{}.vmr".format(basename, SUFFIX, thr_min, thr_max)
bvbabel.vmr.write_vmr(outname_vmr, vmr_header, vmr_data)

print("---")
# print(f"Min: {thr_min} | Max: {thr_max}")
print("---")

print("\nFinished.\n")
