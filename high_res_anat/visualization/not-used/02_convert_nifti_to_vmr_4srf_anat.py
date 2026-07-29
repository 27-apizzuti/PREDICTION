"""Read Nifti write BrainVoyager VMR and V16 (anatomical image) files."""

import os
import bvbabel
import nibabel as nb
import numpy as np
import pprint
import shutil

# FILE = "/Users/faruk/data/data-angio_2025/96_multi_surface/sub-01_crop_ups2X_LH_rim-06_borderized_metric_equidist_25percent_4srf.nii.gz"
# FILE = "/Users/faruk/data/data-angio_2025/96_multi_surface/sub-01_crop_ups2X_LH_rim-06_borderized_metric_equidist_50percent_4srf.nii.gz"
# FILE = "/Users/faruk/data/data-angio_2025/96_multi_surface/sub-01_crop_ups2X_LH_rim-06_borderized_metric_equidist_75percent_4srf.nii.gz"
FILE = "/mnt/h/PREDICTION/sub-01/sess-01/derivatives/segmentation/freesurfer/surface_brainvoyager/sub-01_part-mag_ME3DEPI_crop_ups2X_prepped_echo-mean_recip2_n4_brainmasked.nii.gz"

SUFFIX = "bvbabel"

# =============================================================================
# Load Nifti
nii = nb.load(FILE)
nii_orig = np.asarray(nii.dataobj)
nii_orig.astype(np.uint8)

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
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

dims = nii_data.shape
voxdims = [nii.header["pixdim"][1],
           nii.header["pixdim"][2],
           nii.header["pixdim"][3]]

print("\n" + "="*79 + "\nNIFTI HEADER\n" + "="*79)
print(nii.header)

# -----------------------------------------------------------------------------
# Create VMR
vmr_header, vmr_data = bvbabel.vmr.create_vmr()

# Update VMR data (type cast nifti data to uint8 after range normalization)
vmr_data = np.copy(nii_data)
thr_min, thr_max = np.percentile(vmr_data[vmr_data != 0], [0, 100])
vmr_data[vmr_data > thr_max] = thr_max
vmr_data[vmr_data < thr_min] = thr_min
vmr_data = vmr_data - thr_min
vmr_data = vmr_data / (thr_max - thr_min) * 225  # Special BV range
vmr_data = np.asarray(vmr_data, dtype=np.ubyte)

# vmr_data[vmr_data > 0] = 240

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
vmr_header["VMROrigV16MaxValue"] = 3
vmr_header["VMROrigV16MeanValue"] = 2
vmr_header["VMROrigV16MinValue"] = 0
vmr_header["VoxelResolutionInTALmm"] = 1
vmr_header["VoxelResolutionVerified"] = 1
vmr_header["VoxelSizeX"] = voxdims[0]
vmr_header["VoxelSizeY"] = voxdims[1]
vmr_header["VoxelSizeZ"] = voxdims[2]

print("\n" + "="*79 + "\nVMR HEADER\n" + "="*79)
pprint.pprint(vmr_header)

# Save VMR
basename = FILE.split(os.extsep, 1)[0]
outname_vmr = "{}_{}.vmr".format(basename, SUFFIX)
bvbabel.vmr.write_vmr(outname_vmr, vmr_header, vmr_data)

print("\nFinished.\n")
