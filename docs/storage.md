# Storage & data

Large imaging datasets are only useful if they can be found, read efficiently and analysed again
later. We keep data in place on institutional storage, convert them to open formats, and version
what goes into each analysis.

## From acquisition to archive

1. **Ingest**: data from the microscope are written once to institutional storage (RFS).
2. **Convert**: vendor files are converted to chunked, multiscale OME-Zarr where it helps analysis and sharing.
3. **Version**: each analysis runs on an immutable, versioned batch of data.
4. **Describe**: manifests, checksums, the pipeline configuration and the catalogue entry are recorded with the results.
5. **Archive**: finished datasets and results are archived, on institutional storage or a cloud archive
   tier, so an analysis can be re-run with the same result years later.

!!! tip "Planning a large experiment?"
    Talk to us before you start acquiring: storage space, file formats and transfer routes are much
    easier to arrange in advance than once terabytes are waiting on an acquisition PC.

## Where your data live

<div class="grid cards" markdown>

-   ![Browsing central storage in the BIA Hub](assets/img/infra/rfs-browse.jpg){ .bia-card-img loading=lazy }

    :material-folder-network: **Research File Service (RFS)**

    ---

    The University of Oxford's managed, backed-up research storage. Microscope data land on RFS once
    and our tools read them in place, so large datasets are not copied around.

    [:material-information-outline: How to get RFS storage](#rfs){ data-dialog="rfs-dialog" }

-   ![From the microscope through vendor formats to OME-Zarr v3 and cloud storage](assets/img/poster/data-pipeline.png){ .bia-card-img loading=lazy }

    :material-cube-scan: **Open formats**

    ---

    Vendor files converted to chunked, multiscale [OME-Zarr](https://ngff.openmicroscopy.org/), so tools
    read only the bytes they need, locally or from object storage.

    Official pages: [OME-Zarr](https://ngff.openmicroscopy.org/) /
    [NGFF specification](https://ngff.openmicroscopy.org/specifications/) /
    [Zarr](https://zarr.dev/) / [OME](https://www.openmicroscopy.org/)

-   ![Cloud storage](assets/img/infra/rfs.png){ .bia-card-img loading=lazy }

    :material-cloud-lock-outline: **AWS tiered storage and data stewardship**

    ---

    Consultancy on AWS storage tiers, from S3 for active data to archive tiers for long-term retention,
    and data stewardship: organisation, metadata, retention and sharing plans for your project.

-   ![Data management plan and secure data](assets/img/infra/governance.svg){ .bia-card-img loading=lazy }

    :material-shield-account-outline: **Data governance**

    ---

    Help at the grant-application stage with data management plans and costing storage and compute.
    For sensitive data, including human and patient-derived images, we advise on privacy, pseudonymisation
    and access control, and help you find secure, University-approved solutions before any data are shared.

</div>

## Why OME-Zarr: reading speed

Converted data open faster, especially for previews, because tools read only the chunks they need.

| Dataset | Reader | Read | Vendor format | OME-Zarr | Speed-up |
|---|---|---|---|---|---|
| 48.2 GiB CZI, 2D slide scan | pylibCZIrw | Preview | 90.6 ms | 36.3 ms | 2.5 times |
| | | Full resolution | 44.0 s | 38.0 s | 1.2 times |
| 28.1 GiB TIFF, 3D lightsheet | tifffile | Preview | 441 ms | 250 ms | 1.8 times |
| | | Full resolution | 65.0 s | 62.9 s | 1.0 times |

<small>Preview: about 2048 px wide (2D), every Z at 1/8 XY (3D). TIFF full resolution read from cold disk.</small>

![Zarr v3 sharded layout: image pyramid, label masks, per-cell tables and annotations, with single chunks read on demand; findable, accessible, interoperable, reusable](assets/img/poster/zarr-sharded.png){ .bia-figure }

<dialog id="rfs-dialog" class="bia-dialog" aria-labelledby="rfs-dialog-title">
<div markdown>

<button class="bia-dialog__close" data-dialog-close aria-label="Close">×</button>

<p id="rfs-dialog-title" class="bia-dialog__title" role="heading" aria-level="2">Research File Service (RFS)</p>

RFS is the University of Oxford's central storage for research data, run by IT Services.

**Who can request it**: Principal Investigators and researchers from any division. Please discuss your
storage needs with your local IT support team first, to make sure RFS is the right place for your data.

**How to request**: search for "RFS" in the IT Self Service Catalogue. The same request lets you ask for
new storage, add or remove users, change the allocation or end date, change owners, or close a project.
Please name two owners, in case one leaves or is away.

**Access**: everyone signs in with Oxford Single Sign-On, and needs an in-date University card. Owners
grant and remove access for users in the RFS self-service portal, revoke it promptly when people leave or
change roles, and review it at least once a year. Internal users connect through a mapped network drive;
external guests use the web portal.

**Cost**: free at the point of use for up to 20 TB of research data. Larger projects can buy extra storage
in yearly blocks; contact RFS help to discuss requirements.

**Security**: devices used to reach RFS must lock the screen automatically after inactivity, and you
should lock or log out whenever you leave a system unattended.

[:material-open-in-new: RFS page on the University intranet](https://unioxfordnexus.sharepoint.com/sites/OXINTRANET-it-digital/SitePages/Research-File-Service.aspx){ .md-button target=_blank rel=noopener }
<small>(Oxford login required)</small> / RFS help: [rfs-help@it.ox.ac.uk](mailto:rfs-help@it.ox.ac.uk)

We are happy to help you estimate how much storage an imaging project needs.

</div>
</dialog>
