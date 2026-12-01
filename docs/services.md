# Services

We work with researchers at every stage, from planning an imaging experiment to publishing
the analysis. Our focus is **user enablement**: workflows you can understand, re-run and cite.

## Our approach

![Three pillars, FAIR data, HPC compute and algorithm development, meeting in the bioimage analysis service; from sample to analysis to knowledge](assets/img/poster/pillars.png){ .bia-figure }

We provide bioimage analysis as a service built on three pillars, **data**, **compute** and
**algorithms**, delivered end to end through AI-native workflows.

## How a project runs

```mermaid
flowchart LR
  A[Your question] --> B[Co-design and<br>pilot imaging]
  B --> C[Pipeline design]
  C --> D[Finalise details<br>and validation]
  D --> E[Batch computation<br>workstation / HPC]
  E --> F[Results, code<br>and hand-over]
```

!!! tip "Do talk to us before you image"
    The most useful time to get in touch is before your first imaging session, not after a few hundred
    images have been acquired. Small choices at the microscope (objective, sampling, labels, time interval,
    file format) often decide what can be measured later, and they are far easier to settle at the start
    than to work around afterwards.

1. **Your question**: tell us about the biological question, the sample and roughly how much data you expect.
2. **Co-design and pilot imaging**: our advanced microscopists and image analysts work out the imaging
   method with you, and we analyse a first pilot batch together to check that the images can answer the question.
3. **Pipeline design**: we agree an analysis plan and test it on a representative subset.
4. **Finalise**: parameters, quality control and outputs are agreed with you.
5. **Batch computation**: the full dataset runs on the right tier, from a workstation to a GPU cluster.
6. **Hand-over**: you receive the results, the versioned pipeline and documentation, so the analysis can
   be repeated.

## Booking

Microscopes and analysis workstations are booked through the facility's PPMS system:
[log in to PPMS](https://ppms.eu/kennedy-ox/login/?pf=2){ .md-button }

New users: please [contact us](contact.md) first for an induction and an account.

## Analysis workstations

Facility analysis workstations, booked in PPMS. Each has the vendor software for its microscope, plus
GPU acceleration for deep-learning tools.

### Microscope analysis PCs (Windows)

| Workstation | Site | GPU | RAM | Software |
|---|---|---|---|---|
| ZEISS Lattice Lightsheet 7 analysis PC | IDRM | NVIDIA Quadro P6000, 24 GB | 512 GB | ZEN, arivis Pro |
| ZEISS LSM 980 analysis PC | IDRM | NVIDIA RTX 4000, 8 GB | 512 GB | ZEN, arivis Pro |
| ZEISS LSM 980 analysis PC | KIR | NVIDIA Quadro P4000, 8 GB | 192 GB | ZEN, arivis Pro |
| Imaris workstation | KIR | NVIDIA RTX 4000 Ada, 20 GB | 256 GB | Imaris, WSL2 for Linux tools |

### Linux and GPU systems

| System | Site | GPU | RAM | Use |
|---|---|---|---|---|
| Linux workstation | KIR | 2 × NVIDIA RTX A4500, 20 GB each | 256 GB | Python and GPU pipelines; Windows VM with GPU passthrough for arivis |
| Shared GPU analysis servers | KIR | | | Background jobs and web services such as smart-microscopy processing, on request |

For jobs larger than a workstation, see [Compute & HPC](data-hpc.md).

## What we offer

<div class="grid cards" markdown>

-   ![Microscope](assets/img/services/consultation.png){ .bia-card-img loading=lazy }

    :material-chat-question: **Consultation**

    ---

    Experiment and acquisition planning with analysis in mind; choosing tools and data formats.

-   ![Whole-slide analysis pipeline](assets/img/services/pipeline.jpg){ .bia-card-img loading=lazy }

    :material-pipe: **Pipeline development**

    ---

    Bespoke segmentation, tracking and quantification workflows built around your question.

-   ![Tiled detection and tracking of thousands of nuclei](assets/img/services/hpc.jpg){ .bia-card-img loading=lazy }

    :material-server: **Batch and HPC computing**

    ---

    Running large analyses on GPU workstations and clusters, without you managing environments.

-   ![Chunked OME-Zarr layout](assets/img/services/data.svg){ .bia-card-img loading=lazy }

    :material-database: **Data management**

    ---

    Conversion to OME-Zarr, structured storage, metadata and versioned datasets.

-   ![Opening a whole slide in Python](assets/img/services/training.jpg){ .bia-card-img loading=lazy }

    :material-school: **Training**

    ---

    Hands-on help with our tools and with community software such as Fiji, napari and QuPath.

-   ![Wavu runs scripts from Fiji, napari and VS Code](assets/img/services/software.svg){ .bia-card-img loading=lazy }

    :material-application: **Software you can run yourself**

    ---

    Packaged, documented tools: see the [software catalogue](software/index.md).

</div>

## Roles

!!! info "Analyst and facility, side by side"
    The **bioimage analyst** bridges science and tools: understanding the question, the limits of
    the data and the analysis workflow. The **core facility** provides infrastructure, managed
    software and data access. Together they remove the usual barriers: assumed programming skills,
    GPU setup, developer-only documentation and missing scientific guidance.

## Acknowledging us

If our analysis or software contributed to your work, please acknowledge the
Oxford-ZEISS Centre of Excellence bioimage analysis service, and cite the relevant software.
For substantial intellectual contribution, discuss authorship with us early.
