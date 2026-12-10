"""Copy a tpl-NKI segmentation or mask with the integer values of the ANTs NKI template.

The NKI template of the ANTs project (figshare, NKI.zip, folder NKI/) gives its label images as
integers: T_template_BrainCerebellum-malf.nii.gz (136 MICCAI 2012 labels) and
T_template_BrainCerebellum-malf_6Labels.nii.gz (6 tissue classes), float32, and the masks
T_template_BrainCerebellumMask.nii.gz, T_template_BrainCerebellumExtractionMask.nii.gz and
T_templateExtractionMask.nii.gz, int16 0 and 1. The TemplateFlow copies (desc-malf_dseg,
desc-6_dseg, desc-brain_mask, desc-BrainCerebellumExtraction_mask and
desc-BrainCerebellumRegistration_mask) were stored as uint8 with a scale factor (scl_slope
207/255, 6/255 and 1/255), so they read up to 0.4 off the labels, and truncation loses labels.

This script reads the ANTs file in RAS orientation (as scripts/fix_ras.py did), checks that it
lies on the grid of the TemplateFlow file and holds integers, and writes them with the
TemplateFlow header: segmentations (*_dseg) as int16 and masks (*_mask) as uint8, without
scaling (scl_slope and scl_inter 0), with sform and qform codes 5 (template).

Usage: python restore_labels.py ANTS_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import gzip
import struct
import sys

import nibabel as nb
import numpy as np

src, current, out = sys.argv[1:4]
# suffix -> (NIfTI datatype, bitpix, numpy type)
kinds = {'_dseg.nii.gz': (4, 16, '<i2'), '_mask.nii.gz': (2, 8, '<u1')}
kind = next((v for k, v in kinds.items() if current.endswith(k)), None)
if kind is None:
    raise SystemExit(f'{current}: neither a segmentation (_dseg) nor a mask (_mask)')
datatype, bitpix, code = kind

up, tf = nb.as_closest_canonical(nb.load(src)), nb.load(current)
if up.shape != tf.shape or not np.allclose(up.affine, tf.affine, rtol=0, atol=1e-4):
    raise SystemExit(f'{src}: not on the grid of {current}')
x = up.get_fdata(dtype=np.float64)
info = np.iinfo(code)
if not np.array_equal(x, np.rint(x)) or x.min() < info.min or x.max() > info.max:
    raise SystemExit(f'{src}: values that {np.dtype(code).name} does not hold')

with gzip.open(current, 'rb') as f:
    raw = f.read()
if struct.unpack('<i', raw[:4])[0] != 348 or raw[344:348] != b'n+1\0':
    raise SystemExit(f'{current}: not a little-endian single-file NIfTI-1 image')
header = bytearray(raw[: int(struct.unpack('<f', raw[108:112])[0])])
header[70:74] = struct.pack('<hh', datatype, bitpix)
header[112:120] = struct.pack('<ff', 0.0, 0.0)
header[252:256] = struct.pack('<hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(bytes(header) + x.astype(code).tobytes(order='F'))
