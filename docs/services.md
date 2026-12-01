# Services

We work with researchers at every stage, from planning an imaging experiment to publishing
the analysis. Our focus is **user enablement**: workflows you can understand, re-run and cite.

## How a project runs

```mermaid
flowchart LR
  A[Your question<br>and data] --> B[Pipeline design]
  B --> C[Finalise details<br>and validation]
  C --> D[Batch computation<br>workstation / HPC]
  D --> E[Results, code<br>and hand-over]
```

1. **Request**: tell us the biological question, the microscope and the data volume.
2. **Pipeline design**: we agree an analysis plan and test it on a representative subset.
3. **Finalise**: parameters, quality control and outputs are agreed with you.
4. **Batch computation**: the full dataset runs on the right tier, from a workstation to a GPU cluster.
5. **Hand-over**: results, the versioned pipeline and documentation so the analysis can be repeated.

## Booking

Microscopes and analysis workstations are booked through the facility's PPMS system:
[log in to PPMS](https://ppms.eu/kennedy-ox/login/?pf=2){ .md-button }

New users: please [contact us](contact.md) first for an induction and an account.

## What we offer

<div class="grid cards" markdown>

-   :material-chat-question: **Consultation**

    ---

    Experiment and acquisition planning with analysis in mind; choosing tools and data formats.

-   :material-pipe: **Pipeline development**

    ---

    Bespoke segmentation, tracking and quantification workflows built around your question.

-   :material-server: **Batch and HPC computing**

    ---

    Running large analyses on GPU workstations and clusters, without you managing environments.

-   :material-database: **Data management**

    ---

    Conversion to OME-Zarr, structured storage, metadata and versioned datasets.

-   :material-school: **Training**

    ---

    Hands-on help with our tools and with community software such as Fiji, napari and QuPath.

-   :material-application: **Software you can run yourself**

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
