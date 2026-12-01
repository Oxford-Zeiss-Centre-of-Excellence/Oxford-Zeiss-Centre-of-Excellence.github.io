# Compute & HPC

Modern microscopes produce data faster than desktop tools can handle: a lattice lightsheet can
write hundreds of MB per second for days. We provide a path from the microscope to the right
compute, without copying data around unnecessarily. For where the data live, see
[Storage & data](storage.md).

## HPC service

Our HPC service is backed by two clusters:

<div class="grid cards" markdown>

-   ![BMRC, Biomedical Research Computing](assets/img/infra/bmrc-logo.png){ .bia-card-img loading=lazy }

    :material-server-network: **BMRC**

    ---

    University of Oxford Biomedical Research Computing: CPU and GPU nodes (A100, GH200) with Slurm,
    close to institutional storage. Our default for batch analysis.

-   ![Bristol Centre for Supercomputing (BriCS), home of Isambard-AI](assets/img/infra/brics-logo.png){ .bia-card-img loading=lazy }

    :material-chip: **Isambard-AI**

    ---

    UK national AI supercomputer built on NVIDIA GH200, for the largest GPU workloads such as
    model training and large-scale inference.

</div>

## Compute tiers

| Tier | Typical use |
|---|---|
| Personal computer | Viewing, small analyses, notebooks |
| Analysis workstations | Heavy GUI work (ZEN, arivis, Imaris), GPU deep learning, overnight runs |
| On-premise and edge servers | Shared GPU services, smart-microscopy processing near the instrument |
| [BMRC](https://www.medsci.ox.ac.uk/for-staff/resources/bmrc) cluster | Large batch jobs on CPU and GPU nodes (A100, GH200) with Slurm |
| [Isambard-AI](https://www.isambard.ac.uk/) | Very large GPU workloads on NVIDIA GH200 |

We help you choose the tier, package the workflow (containers, pixi environments) and run it.
For cluster how-tos, see the Kennedy Institute's
[research computing hub](https://kir-rescomp.github.io/kir-researchcomp-hub/).

## Benchmarks

Our GPU benchmarking of bioimage workloads on A100 and GH200 is open:
[bia_benchmarking](https://github.com/jackyko1991/bia_benchmarking). Distributed tracking with
[Ultrack-Cluster](https://github.com/bpi-oxford/Ultrack-Cluster) reached a 9 to 12 times speed-up on 16 tasks.
