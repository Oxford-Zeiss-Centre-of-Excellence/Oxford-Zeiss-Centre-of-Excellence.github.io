# Compute & HPC

Modern microscopes produce data faster than desktop tools can handle: a lattice lightsheet can
write hundreds of MB per second for days. We provide a path from the microscope to the right
compute, without copying data around unnecessarily. For where the data live, see
[Storage & data](storage.md).

## HPC service

Our HPC service runs on BMRC and Isambard-AI, and we also support users on the CCB cluster, with help from
the Kennedy Institute research computing team:

<div class="grid cards" markdown>

-   ![BMRC, Biomedical Research Computing](assets/img/infra/bmrc-logo.png){ .bia-card-img loading=lazy }

    :material-server-network: **BMRC**

    ---

    University of Oxford Biomedical Research Computing: CPU and GPU nodes (A100, GH200) with Slurm,
    close to institutional storage. Our default for batch analysis.

    [:material-open-in-new: BMRC website](https://www.medsci.ox.ac.uk/for-staff/resources/bmrc){ target=_blank rel=noopener }

-   ![MRC Weatherall Institute of Molecular Medicine](assets/img/infra/wimm-logo.png){ .bia-card-img loading=lazy }

    :material-server: **CCB**

    ---

    The MRC Weatherall Institute of Molecular Medicine Centre for Computational Biology cluster. We
    support users who run their imaging analyses on CCB.

    [:material-open-in-new: CCB HPC website](https://www.imm.ox.ac.uk/facilities/ccb-high-performance-computing){ target=_blank rel=noopener }

-   ![Bristol Centre for Supercomputing (BriCS), home of Isambard-AI](assets/img/infra/brics-logo.png){ .bia-card-img loading=lazy }

    :material-chip: **Isambard-AI**

    ---

    UK national AI supercomputer built on NVIDIA GH200, for the largest GPU workloads such as
    model training and large-scale inference.

    [:material-open-in-new: Isambard-AI website](https://www.bristol.ac.uk/supercomputing/isambard-ai/){ target=_blank rel=noopener }

-   ![Kennedy Institute of Rheumatology](assets/logos/kennedy-logo.png){ .bia-card-img loading=lazy }

    :material-book-open-page-variant: **KIR Research Computing Hub**

    ---

    The Kennedy Institute's research computing team: how-to guides for BMRC, training courses and
    HPC support documentation.

    [:material-open-in-new: HPC support documentation](https://kir-rescomp.github.io/kir-researchcomp-hub/#hpc-bmrc-support-documentation){ target=_blank rel=noopener }

</div>

## Compute tiers

![From edge to cloud: edge AI unit at the microscope, workstations and on-premise servers, and HPC clusters](assets/img/poster/compute-tiers.png){ .bia-figure }

| Tier | Typical use |
|---|---|
| Personal computer | Viewing, small analyses, notebooks |
| Analysis workstations | Heavy GUI work (ZEN, arivis, Imaris), GPU deep learning, overnight runs |
| On-premise and edge servers | Shared GPU services, smart-microscopy processing near the instrument |
| [BMRC](https://www.medsci.ox.ac.uk/for-staff/resources/bmrc) cluster | Large batch jobs on CPU and GPU nodes (A100, GH200) with Slurm |
| [CCB](https://www.imm.ox.ac.uk/facilities/ccb-high-performance-computing) cluster | Batch jobs for users based at the MRC WIMM |
| [Isambard-AI](https://www.bristol.ac.uk/supercomputing/isambard-ai/) | Very large GPU workloads on NVIDIA GH200 |

We help you choose the tier, package the workflow (containers, pixi environments) and run it.
For cluster how-tos, see the Kennedy Institute's
[research computing hub](https://kir-rescomp.github.io/kir-researchcomp-hub/#hpc-bmrc-support-documentation).

## GPU hardware

| | A100 | GH200 | GH200 |
|---|---|---|---|
| Hosting | Oxford BMRC | Oxford BMRC | BriCS Isambard-AI |
| GPUs | 40 (16 + 24) | 40 | 5,448 |
| GPU memory | 40 / 80 GB | 144 GB | 96 GB |
| CPU | x86_64 | Arm Grace | Arm Grace |
| Bandwidth | about 64 GB/s | 900 GB/s | 900 GB/s |

One workflow runs on a workstation and scales across cluster nodes unchanged: each step pins its own
environment or container, so tasks run across x86 and ARM64 nodes in a single workflow.

## Benchmarks

![CytoTactix HPC scaling with SLURM jobs, and GH200 speed-up over A100 for Cellpose-SAM, StarDist, Noise2Void and PlantSeg 3D](assets/img/poster/compute-bench.png){ .bia-figure }

Our benchmark of bioimage models is open: [BIA Benchmark](https://github.com/jackyko1991/bia_benchmarking)
compares speed, memory and energy on NVIDIA and AMD GPUs, from workstation cards to the A100, GH200 and
MI355X, and a Google TPU. Splitting one dataset over up to 16 GPUs kept 92 to 96% of perfect scaling,
not counting loading and queueing.

[Which device should I use?](https://jackyko1991.github.io/bia_benchmarking/){ .md-button target=_blank rel=noopener }

Distributed tracking with
[Ultrack-Cluster](https://github.com/bpi-oxford/Ultrack-Cluster) reached a 9 to 12 times speed-up on 16 tasks.
