"""Write a tissue probability map of tpl-MNI152NLin2009aAsym from the MNI's file, unchanged.

The MNI's NIfTI distribution of the template (mni_icbm152_nlin_asym_09a_nifti.zip, June 2010)
stores the CSF, GM and WM maps as int16 with scl_slope 1.5259e-05 and scl_inter 0.50000763,
so that they read as 0 to 1. The copies added to TemplateFlow in March 2022 held these values
rescaled to 0 to 1 again in float32. This script keeps the MNI's stored integers and scaling,
as the files of tpl-MNI152NLin2009aSym do, and only sets the qform to the sform (code 4,
MNI152) and the spatial unit to mm.

Usage: python copy_probsegs.py MNI_FILE OUT_FILE
e.g.   python copy_probsegs.py mni_icbm152_csf_tal_nlin_asym_09a.nii \
           tpl-MNI152NLin2009aAsym_res-1_label-CSF_probseg.nii.gz
"""

import sys

import nibabel as nb
import numpy as np


def main(src, out):
    im = nb.load(src)
    stored = np.asanyarray(im.dataobj.get_unscaled())
    if stored.dtype != np.int16:
        raise SystemExit(f'{src}: expected int16 storage, found {stored.dtype}')
    hdr = im.header.copy()
    nii = nb.Nifti1Image(stored, im.affine, hdr)
    nii.header.set_slope_inter(im.dataobj.slope, im.dataobj.inter)
    nii.header.set_sform(im.affine, 4)
    nii.header.set_qform(im.affine, 4)
    nii.header.set_xyzt_units(xyz='mm')
    nii.to_filename(out)


if __name__ == '__main__':
    main(*sys.argv[1:3])
