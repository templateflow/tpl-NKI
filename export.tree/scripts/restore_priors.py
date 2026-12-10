"""Copy a tpl-NKI tissue probability map with the values of the ANTs NKI priors, on the T1w grid.

The six tissue priors of the ANTs NKI template (figshare, NKI.zip, NKI/Priors/priors1.nii.gz to
priors6.nii.gz: CSF, cortical gray matter, white matter, subcortical gray matter, brainstem,
cerebellum) share the grid of its T1w. The TemplateFlow copies (label-CSF, label-CGM, label-WM,
label-SCGM, label-BS and label-CBM probseg) held the same arrays, but their header placed them
1 mm anterior (origin y -99.76 mm instead of -100.76 mm).

This script reads the prior in RAS orientation, checks that it lies on the grid of the
TemplateFlow T1w, and stores round(x / slope) as int16 with scl_slope = max(x) / 32767 and
scl_inter 0: the file reads as the prior's values within half a step. The header is the
TemplateFlow probseg's with the grid of the T1w and sform and qform codes 5 (template).

Usage: python restore_priors.py PRIOR_FILE TEMPLATEFLOW_PROBSEG TEMPLATEFLOW_T1W OUT_FILE
"""

import sys

import nibabel as nb
import numpy as np

src, current, t1w, out = sys.argv[1:5]
up, tf, ref = nb.as_closest_canonical(nb.load(src)), nb.load(current), nb.load(t1w)
if up.shape != ref.shape or not np.allclose(up.affine, ref.affine, rtol=0, atol=1e-4):
    raise SystemExit(f'{src}: not on the grid of {t1w}')
if tf.shape != up.shape:
    raise SystemExit(f'{current}: not the shape of {src}')
x = up.get_fdata(dtype=np.float64)
if x.min() < 0:
    raise SystemExit(f'{src}: negative values')
# the header stores the slope as float32: round with that value, so every voxel reads within
# half a step of the prior's value
slope = float(np.float32(x[x > 0].max() / np.iinfo(np.int16).max))
data = np.round(x / slope)
if data.max() > np.iinfo(np.int16).max:
    raise SystemExit(f'{src}: its maximum does not fit int16 with this slope')
hdr = tf.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), ref.affine, hdr)
nii.header.set_sform(ref.affine, 5)
nii.header.set_qform(ref.affine, 5)
nii.header.set_slope_inter(slope, 0.0)
nii.to_filename(out)
