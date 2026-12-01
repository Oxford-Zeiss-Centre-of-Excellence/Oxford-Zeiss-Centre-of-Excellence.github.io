# Analysis workstations

Facility analysis workstations, booked in PPMS. Each has the vendor software for its microscope, plus
GPU acceleration for deep-learning tools.

## Microscope analysis PCs (Windows)

| Workstation | Site | GPU | RAM | Software |
|---|---|---|---|---|
| ZEISS Lattice Lightsheet 7 analysis PC | IDRM | NVIDIA Quadro P6000, 24 GB | 512 GB | ZEN, arivis Pro |
| ZEISS LSM 980 analysis PC | IDRM | NVIDIA RTX 4000, 8 GB | 512 GB | ZEN, arivis Pro |
| ZEISS LSM 980 analysis PC | KIR | NVIDIA Quadro P4000, 8 GB | 192 GB | ZEN, arivis Pro |
| Imaris workstation | KIR | NVIDIA RTX 4000 Ada, 20 GB | 256 GB | Imaris, WSL2 for Linux tools |

!!! info "Imaris on the analysis PCs"
    An Imaris Satellite licence is available on these workstations on request. Please
    [contact us](contact.md) before your session so it can be set up.

## Linux and GPU systems

| System | Site | CPU | GPU | RAM | Use |
|---|---|---|---|---|---|
| Linux workstation | KIR | AMD Ryzen Threadripper PRO 5955WX, 16 cores / 32 threads | 2 × NVIDIA RTX A4500, 20 GB each | 256 GB | Ubuntu 24.04; Python and GPU pipelines; Windows VM with GPU passthrough for arivis |
| GPU analysis server | KIR | Intel Xeon W-2245, 8 cores / 16 threads | NVIDIA Quadro RTX 4000, 8 GB | 128 GB | Ubuntu 24.04, 3.2 TB local storage; background jobs and web services such as smart-microscopy processing |

Book through [PPMS](https://ppms.eu/kennedy-ox/login/?pf=2). New users, please [contact us](contact.md) first for an
induction. For jobs larger than a workstation, see [Compute & HPC](data-hpc.md).
