# ANTs' NKI-1 template

A T1-weighted average of the head of 30 participants of the Nathan Kline Institute (NKI)/Rockland
Sample, with brain masks and probability maps, six tissue priors, and two label images made by
multi-atlas label fusion. Brian Avants and Nicholas Tustison built it with ANTs (Advanced
Normalization Tools) and used it for the NKI data of their evaluation of ANTs and FreeSurfer
cortical thickness (Tustison et al., 2014). They distribute it as `NKI.zip` in their figshare record
"ANTs/ANTsR Brain Templates" (https://doi.org/10.6084/m9.figshare.915436.v2), for use with ANTs and
ANTsR, with other templates, among them one of 13 NKI children aged 10 and under
(`NKI10andUnder.zip`). ANTsPyNet (https://github.com/ANTsX/ANTsPyNet) downloads the same T1w as its
"nki" template. The sister template in TemplateFlow is OASIS30ANTs, from the same record.

## Participants

The authors describe the template's sample only as "Random selection from all datasets ... likely
average age ~ 35 - 40 with a large standard deviation" (the figshare record). A paragraph commented
out of the LaTeX sources of the manuscript of Tustison et al. (2014), in Nicholas Tustison's GitHub
repository https://github.com/ntustison/KapowskiChronicles, says that it "was created from 30
randomly sampled subjects". No source lists them or gives their ages or sex. TemplateFlow's
`template_sample.tsv` listed instead the 13 children of `NKI10andUnder.zip`; TemplateFlow 2.0 removes
it and has no participants table for this template (released clients still find the old file under
its old name).

The NKI/Rockland Sample shared the data of its pilot phase through the International Neuroimaging
Data-Sharing Initiative (INDI), whose page (http://fcon_1000.projects.nitrc.org/indi/pro/nki.html)
describes "data obtained from individuals between the ages of 4 and 85 year-old". The participants
"consented in writing to unrestricted distribution of anonymous data", and identifying facial
features were removed from their anatomical images (Nooner et al., 2012). The template presumably
samples the pilot: a commented-out footnote of the same LaTeX sources dates the download of the NKI
images to September 2012, and the next phase began recruiting in March 2012 and released data in
December 2012 (Nooner et al., 2012). The INDI page links the pilot's MPRAGE protocol (sagittal,
Siemens MAGNETOM TrioTim, 1 mm isotropic voxels, TR 2500 ms, TE 3.5 ms, TI 1200 ms, flip angle 8°)
and a "SHORTER sequence"; no source says which the 30 scans used.

## Methods

Tustison et al. (2014) describe the method; this section follows their LaTeX sources. The template
was built with the symmetric group normalization of ANTs (SyGN; Avants et al., 2010, 2011a), which
alternates between estimating the average and registering each image to it; another version of the
manuscript in the same repository names the script, `antsMultivariateTemplateConstruction.sh`. No
source gives the ANTs version or its parameters. The brain probability map was propagated to the
template by registration of the T1-weighted templates, from a map the sources do not identify.
`label-brain_probseg` includes the cerebellum and `label-brainNoCerebellum_probseg` leaves it out
(their means are 0.98 and 0.016 where the cerebellum prior exceeds 0.5). No source describes the two
larger masks, `desc-BrainCerebellumExtraction_mask` (5.7 million voxels, against 1.3 million in the
brain mask) and `desc-BrainCerebellumRegistration_mask` (4.1 million; the authors'
`T_templateExtractionMask`).

The label images and priors come from the atlases of the MICCAI 2012 Multi-Atlas Labeling challenge
(Landman & Warfield, 2012), OASIS scans labelled by hand by Neuromorphometrics with the brainCOLOR
protocol (Wang & Yushkevich, 2013). A labelled subset of them, which the sources do not clearly
identify, was registered to the template and fused with joint label fusion (Wang et al., 2013),
giving "a labeled, parcellated template consisting of 100+ labels", condensed to six classes: CSF,
cortical gray matter, white matter, deep gray matter, brainstem and cerebellum. The six binary
masks, smoothed with a Gaussian kernel one voxel wide, are the priors. Because the labels did not
describe the extracerebral CSF, the CSF prior was augmented with the CSF posterior of the Atropos
segmentation of the template (Avants et al., 2011b), then subtracted from the other five priors,
which were limited to the range 0 to 1.

`desc-malf_dseg` holds 136 labels: the 134 of the challenge's evaluation (Wang & Yushkevich, 2013)
and the right and left vessels (24 and 21 voxels). Its table keeps the 201 rows of the challenge's
label list, as https://github.com/neuroconductor/malf.templates gives it
(https://github.com/ftdc-picsl/ITK-SNAP_Label_Definitions has the same names, with the 67 labels the
challenge ignored listed in its README); its `note` column says "no voxels in the image" for the 65
labels the image does not hold, which the challenge left out of its results (sulci, "Vitamin E
Tablet", some gyri). `desc-tissues_dseg` (the authors' `T_template_BrainCerebellum-malf_6Labels`)
condenses it: each of the 136 labels falls in one class, the hippocampus and amygdala in cortical
gray matter, the fourth ventricle in the cerebellum, the optic chiasm in the background. Its classes
are 1 CSF, 2 cortical gray matter, 3 subcortical gray matter, 4 white matter, 5 brainstem and 6
cerebellum (`tpl-NKI_desc-tissues_dseg.tsv`, whose `mapping` column gives their BIDS common labels):
labels 3 and 4 swap the order of the authors' priors, as the priors confirm (the deep gray matter
prior averages 0.83 in label 3, the white matter prior 0.86 in label 4).

No source relates the coordinates to a standard space such as MNI-152: they are those of the
authors' files, which place the centroid of the brain mask at (1.2, 10.7, 13.6) mm.

## Files

The files come from `NKI.zip` (the same file in versions 1 and 2 of the figshare record).
TemplateFlow added them in October 2018, all but the six priors reoriented to RAS on the authors'
world grid (`scripts/fix_ras.py`); the priors were the authors' files until the copies of December
2018. Its copies of December 2018 stored the two segmentations and the three masks as uint8 with a
scale factor (`scl_slope` 207/255, 6/255 and 1/255), so they read up to 0.4 off the labels and
truncating them lost labels, and the header of the six priors placed them 1 mm anterior to the T1w
(origin y -99.76 mm instead of -100.76 mm); how these copies were made is not recorded.

In December 2026, TemplateFlow wrote these images again from `NKI.zip` (see `CHANGES`): the
segmentations as int16 and the masks as uint8, with the authors' integers and without scaling
(`scripts/restore_labels.py`); the priors on the grid of the T1w, as int16 with `scl_slope` the
maximum over 32767 and `scl_inter` 0, so they read as the authors' values within half a step, at
most 1.53e-05 (`scripts/restore_priors.py`). All 15 images now carry NIfTI sform and qform codes 5
(template) instead of 2 (aligned) or 1 (scanner) (`scripts/set_xform_codes.py`); the T1w, the brain
T1w and the two brain probability maps keep the authors' float32 values. TemplateFlow 2.0 renames
`desc-6_dseg` to `desc-tissues_dseg` and `label-SCGM_probseg` to `label-SGM_probseg`.

| Files | Content |
|---|---|
| `res-1` `T1w` | The template, at 1 mm (192 × 256 × 256 voxels) |
| `res-1` `desc-brain_T1w` | The template within the brain mask |
| `res-1` `desc-brain_mask` | Brain mask, cerebellum included |
| `res-1` `label-brain_probseg`, `label-brainNoCerebellum_probseg` | Brain probability maps, with and without the cerebellum |
| `res-1` `desc-BrainCerebellumExtraction_mask`, `desc-BrainCerebellumRegistration_mask` | The two larger masks (above) |
| `res-1` `label-{CSF,CGM,WM,SGM,BS,CBM}_probseg` | The six tissue priors |
| `res-1` `desc-tissues_dseg` | Six tissue classes (`tpl-NKI_desc-tissues_dseg.tsv`) |
| `res-1` `desc-malf_dseg` | 136 labels of the MICCAI 2012 challenge (`tpl-NKI_desc-malf_dseg.tsv`) |

## License

The template is distributed under CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`), the license of the
authors' figshare record (its OAI-PMH and DataCite records; figshare's API gives none). Its sources
were shared under other terms. The INDI page of the pilot gives "Creative Commons License:
Attribution - Non-Commercial". The MICCAI 2012 atlases, from which the priors and label images were
made, were "released under the Creative Commons Attribution-NonCommercial license" (the LaTeX
sources of Tustison et al., 2014; the figshare description adds "with no end date"), and their scans
come from OASIS, whose data use terms (https://sites.wustl.edu/oasisbrains/) provide its data "for
non-commercial, academic research purposes only". No source says how these terms bear on the
template.

## References

- Avants BB, Yushkevich P, Pluta J, Minkoff D, Korczykowski M, Detre J, Gee JC (2010). The optimal
  template effect in hippocampus studies of diseased populations. NeuroImage 49(3):2457-2466.
  https://doi.org/10.1016/j.neuroimage.2009.09.062
- Avants BB, Tustison NJ, Song G, Cook PA, Klein A, Gee JC (2011a). A reproducible evaluation of
  ANTs similarity metric performance in brain image registration. NeuroImage 54(3):2033-2044.
  https://doi.org/10.1016/j.neuroimage.2010.09.025
- Avants BB, Tustison NJ, Wu J, Cook PA, Gee JC (2011b). An open source multivariate framework for
  n-tissue segmentation with evaluation on public data. Neuroinformatics 9(4):381-400.
  https://doi.org/10.1007/s12021-011-9109-y
- Avants B, Tustison N (2018). ANTs/ANTsR Brain Templates (v2) [Data set]. figshare.
  https://doi.org/10.6084/m9.figshare.915436.v2
- Landman B, Warfield S (2012). MICCAI 2012 workshop on multi-atlas labeling. In: MICCAI Grand
  Challenge and Workshop on Multi-Atlas Labeling. Nice, France: CreateSpace Independent Publishing
  Platform.
- Nooner KB, Colcombe SJ, Tobe RH, Mennes M, Benedict MM, Moreno AL, et al. (2012). The NKI-Rockland
  Sample: a model for accelerating the pace of discovery science in psychiatry. Front Neurosci
  6:152. https://doi.org/10.3389/fnins.2012.00152
- Tustison NJ, Cook PA, Klein A, Song G, Das SR, Duda JT, Kandel BM, van Strien N, Stone JR, Gee JC,
  Avants BB (2014). Large-scale evaluation of ANTs and FreeSurfer cortical thickness measurements.
  NeuroImage 99:166-179. https://doi.org/10.1016/j.neuroimage.2014.05.044
- Wang H, Suh JW, Das SR, Pluta JB, Craige C, Yushkevich PA (2013). Multi-atlas segmentation with
  joint label fusion. IEEE Trans Pattern Anal Mach Intell 35(3):611-623.
  https://doi.org/10.1109/TPAMI.2012.143
- Wang H, Yushkevich PA (2013). Multi-atlas segmentation with joint label fusion and corrective
  learning: an open source implementation. Front Neuroinform 7:27.
  https://doi.org/10.3389/fninf.2013.00027
