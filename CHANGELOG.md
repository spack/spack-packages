# Spack packages v2026.12.0

The v2026.12.0 release of the spack packages comes in sync with version 1.3 of
the Spack tool. This release brings new packages, and version updates and deprecations
that are not made available via backports to previous releases.

## Build Cache

The release tag build cache is published as a single snapshot view under the the combined release mirror.

### Adding the mirror

Add only the release snapshot for the tag `v2026.12.0`

```console
spack mirror add --name v2026.12.0 release-v2026.12.0 s3://spack-binaries/releases/v2026.12/
```

Add the entire release mirror which will include binaries built by patch releases

```console
spack mirror add release-v2026.12 s3://spack-binaries/releases/v2026.12/
```

### Trusting Keys

:key: Signing Key: `2C8DD3224EF3573A42BD221FA8E0CA3C1C2ADA2F`

```console
spack buildcache keys --install --trust release-v2026.12.0
```

## Spack version compatibility

This release continues to use the v2.2 Package API. This is the Package API
version introduced by the Spack v1.0.0 release. Any Spack version 1.0.0 or newer
is compatible with this release of the packages repo.

This release was created against Spack v1.3.0 (3a1be26f69c09a1bd289b3d0b9f49cd4baa05127)
The binary caches themselves are compatible with any Spack v1.0.0 or newer
(any Spack that supports the v3 URL build cache layout).

See the [Package API
Documentation](https://spack.readthedocs.io/en/latest/package_api.html)
for full details on package versioning and compatibility.

## Package statistics

There are now 9215 packages in the spack-packages builtin repo. This
is up from 9095 in the previous release.

## New and removed packages

This release contains a number of deprecations to address CVEs in a number
of projects.

In addition to new deprecations, any package versions deprecated prior to
the v2026.10 release may have been removed.

### New packages

*  ada-url
*  ann
*  aocl-blas
*  aocl-fftw
*  aocl-fftz
*  aocl-lapack
*  aocl-libm
*  aocl-openrng
*  aocl-scalapack
*  asciinema
*  asciinema-agg
*  bioconductor-rcummerbund
*  caffeine
*  cfp
*  chrono
*  cluestering
*  croaring
*  dlv
*  docbook2x
*  extra-cmake-modules
*  fhhos4
*  flux-accounting
*  futhark
*  golangci-lint
*  graphene
*  hipfile
*  kaminpar
*  kdreg2
*  kfparticle
*  kokkos-comm
*  libddla
*  liborc
*  libtracefs
*  libxfce4windowing
*  libxmlb
*  mallard
*  miniz
*  mpg123
*  nono
*  pacman
*  palp
*  perl-mime-base32
*  perl-params-someutil
*  perl-yaml-pp
*  phloem
*  profiler-hub
*  py-aiohttp-retry
*  py-array-api-extra
*  py-array-record
*  py-auth0-python
*  py-autopage
*  py-backports-asyncio-runner
*  py-bambi
*  py-boolean-py
*  py-cwltest
*  py-drawsvg
*  py-duckdb
*  py-durationpy
*  py-einops-exts
*  py-einx
*  py-enlighten
*  py-findpython
*  py-freesasa
*  py-gguf
*  py-hedtools
*  py-httpcore2
*  py-jax-tqdm
*  py-jaxonnxruntime
*  py-jinxed
*  py-jsonschema-rs
*  py-lazy-importer
*  py-legacy-cgi
*  py-license-expression
*  py-meegkit
*  py-mne-icalabel
*  py-msgspec
*  py-numpyro
*  py-onnx-ir
*  py-onnxscript
*  py-outcome
*  py-packageurl-python
*  py-pandas-flavor
*  py-paranoid-scientist
*  py-pingouin
*  py-prefixed
*  py-prometheus-fastapi-instrumentator
*  py-proteus
*  py-pyddm
*  py-pylatexenc
*  py-pymatgen-db
*  py-pypubsub
*  py-pyriemann
*  py-python-sbom
*  py-quarto
*  py-scaffold
*  py-scimba
*  py-scotchpy
*  py-scverse-misc
*  py-simple-parsing
*  py-socksio
*  py-spdx-tools
*  py-ssm-simulators
*  py-tibs
*  py-toil
*  py-trio
*  py-trio-websocket
*  py-truststore
*  py-typer-slim
*  py-uritools
*  py-vcs-versioning
*  py-zipremove
*  r-bayestestr
*  r-capushe
*  r-cigarillo
*  r-coseq
*  r-datawizard
*  r-glmmtmb
*  r-htscluster
*  r-htsfilter
*  r-otel
*  r-performance
*  r-rhandsontable
*  r-rmixmod
*  r-rtmb
*  r-tmb
*  r-watcher
*  rapids-cmake
*  robin-map
*  simdutf
*  sloth
*  snowball
*  ulmblas
*  vte
*  wavpack
*  xfce4-terminal
*  xosview

### Removed packages

*  melissa
*  py-climax
*  py-ctgan
*  py-deepecho
*  py-fastai
*  py-melissa-core
*  py-relion
*  py-sdmetrics
*  py-sdv
*  py-torchbenchmark
*  py-torchdata
*  py-torchmeta
*  py-torchtext
*  the-platinum-searcher
*  topaz-3dem

# Spack packages v2026.10.0

This release brings new packages, package version updates,
and version deprecations that are not made available via backports to previous releases.

## Spack version compatibility

This release continues to use the v2.2 Package API. This is the Package API
version used by the Spack v1.0.0 release. Any Spack version 1.0.0 or newer
is compatible with this release of the packages repo.

This release was tested against Spack v1.2.0 (dbd3112a92ff1f1b2ede3917ae876477e66b9904)
and the environments used to generate the binary caches use new features
that may not be in the latest Spack 1.2 release. The binary caches themselves are
compatible with any Spack v1.0.0 or newer (any Spack that supports the v3
URL build cache layout).

See the [Package API
Documentation](https://spack.readthedocs.io/en/latest/package_api.html)
for full details on package versioning and compatibility.

## Package statistics

There are now 9095 packages in the spack-packages builtin repo. This
is up from 8917 in the previous release.

## New and removed packages

This release contains a number of deprecations to address CVEs in a number
of projects.

In addition to new deprecations, package versions deprecated prior to
the v2026.06 release may have be removed.

### New packages

*  4c-multiphysics
*  arcane-framework
*  ast-grep
*  bali-phy
*  bun
*  calculix
*  calculix-adapter
*  cccl
*  coolprop
*  copacabana
*  csh
*  darma-magistrate
*  darma-vt
*  eventanalysis
*  exacmech
*  fastloess-cpp
*  fastlowess-cpp
*  github-copilot
*  gmgpolar
*  gyselalibxx
*  kind
*  kratos-multiphysics
*  krona
*  libcomm
*  libfci
*  libri
*  libvncserver
*  libwignernj
*  libxs
*  lielab
*  linbox
*  lo2s
*  macaulay2
*  maxbin
*  meshioplusplus
*  metal-cpp
*  mfem-mgis
*  miniprot
*  mlx
*  mp-units
*  ms-gsl
*  multichase
*  noahmp
*  nvbench
*  nvidia-libmathdx
*  opam-num
*  opam-ocamlbuild
*  opam-ocamlfind
*  opencode
*  openms
*  perl-file-copy-recursive-reduced
*  perl-findbin-libs
*  perl-statistics-r
*  perl-statistics-regression
*  pi
*  polyclipper
*  polytope
*  portaudio
*  proteus
*  py-acpype
*  py-albumentationsx
*  py-ale-py
*  py-annotated-doc
*  py-anthropic
*  py-array-api-compat
*  py-arviz-base
*  py-arviz-plots
*  py-arviz-stats
*  py-atb
*  py-cgsmiles
*  py-compressed-tensors
*  py-ctypes-dlpack
*  py-cylc-uiserver
*  py-deisa-ray
*  py-depyf
*  py-dirscape
*  py-docplex
*  py-dotmatch
*  py-dram-bio
*  py-farama-notifications
*  py-formulae
*  py-fortdepend
*  py-grpcio-reflection
*  py-gvec
*  py-gymnasium
*  py-hatch-docstring-description
*  py-hddm-wfpt
*  py-httpx-aiohttp
*  py-httpx-sse
*  py-ijson
*  py-interegular
*  py-iops-benchmark
*  py-jupyter-builder
*  py-kraken-biom
*  py-legacy-api-wrap
*  py-llguidance
*  py-lm-format-enforcer
*  py-mcp
*  py-melissa-online
*  py-meshioplusplus
*  py-nest-asyncio2
*  py-nir
*  py-nodetop
*  py-numkong
*  py-openai-harmony
*  py-outlines-core
*  py-partial-json-parser
*  py-pcpp
*  py-pre-commit-hooks
*  py-pybase64
*  py-pycountry
*  py-pygame-ce
*  py-pykdtree
*  py-pylibjpeg
*  py-pymatgen-core
*  py-pymc
*  py-pyresample
*  py-pyside6
*  py-pytensor
*  py-pytest-lazy-fixtures
*  py-pyvers
*  py-pyyaml-ft
*  py-qiskit
*  py-rapidu
*  py-restrictedpython
*  py-scikit-bio
*  py-scmver
*  py-session-info2
*  py-slurmate
*  py-slurmpast
*  py-slurmwatch
*  py-sounddevice
*  py-sphinx-autoapi
*  py-sphinx-last-updated-by-git
*  py-sphinx-sitemap
*  py-sphinxcontrib-svg2pdfconverter
*  py-sse-starlette
*  py-stable-baselines3
*  py-stim
*  py-tensordict
*  py-treescope
*  py-types-protobuf
*  py-types-rasterio
*  py-warp-lang
*  py-xarray-einstats
*  qt-3d
*  qt-websockets
*  r-apex
*  r-collections
*  r-duckdb
*  r-gage
*  r-languageserver
*  r-lintr
*  r-made4
*  r-org-dr-eg-db
*  r-org-mm-eg-db
*  r-rslurm
*  r-rwiener
*  r-s4arrays
*  r-sankeyd3
*  r-seqinfo
*  r-sparsearray
*  r-swath2stats
*  r-ucsc-utils
*  r-xmlparsedata
*  rapidxml
*  rocprof-trace-decoder
*  sniper
*  snls
*  spooles
*  spy
*  tdls
*  timg
*  tpp
*  triton
*  truchas-pbf
*  xad


# Spack packages v2026.06.0

The v2026.06.0 release of the spack packages is released along with version 1.2 of
the Spack tool. This release brings new packages and package version updates
and deprecations that are not made available via backports to previous releases.

## Spack version compatibility

This release continues to use the v2.2 Package API. This is the Package API
version introduced by the Spack v1.0.0 release. Any Spack version 1.0.0 or newer
is compatible with this release of the packages repo.

This release was tested against Spack v1.2.0 (63943396d634faa92cb59474df3558ec9b9b2425).
The stack environments used to generate the binary caches use new features 
that are part of the Spack 1.2 release. The binary caches themselves are
compatible with any Spack v1.0.0 or newer (any Spack that supports the v3
URL build cache layout).

See the [Package API
Documentation](https://spack.readthedocs.io/en/latest/package_api.html)
for full details on package versioning and compatibility.

## Package statistics

There are now 8917 packages in the spack-packages builtin repo. This
is up from 8752 in the previous release.

## New and removed packages

This release contains a number of deprecations to address CVEs in a number
of projects.

In addition to new deprecations, all package versions deprecated prior to
the v2026.03 release have been removed with a few exceptions.

### New packages

*  adios-catalyst
*  apfelxx
*  aretomo3
*  cimfomfa
*  clingo-bootstrap-pgo
*  coinmp
*  comet
*  cosimio
*  crux-toolkit
*  cry
*  dia-umpire-se
*  dineof
*  epic
*  exchcxx
*  flamegraph
*  fortuno
*  g4adept
*  g4hepem
*  gau2grid
*  gauxc
*  generalbrokenlines
*  gfan
*  ghex
*  gridtools
*  hammer
*  helm
*  hpckit
*  hwmalloc
*  hycom
*  hypredrive
*  icey
*  integratorxx
*  kagen
*  kynema-driver
*  kynema-fmb
*  kynema-sgf
*  kynema-ugf
*  lean4
*  libcifpp
*  libleidenalg
*  libmcfp
*  libsegfault
*  llhttp
*  mille
*  nsjail
*  nvpl-common
*  oc
*  omnictl
*  oomph
*  osmosis
*  partons
*  partons-elementary-utils
*  partons-numa
*  pelican
*  percolator
*  pflare
*  pprof
*  proteowizard
*  py-aiowebdav2
*  py-apprise
*  py-asgi-lifespan
*  py-ast-serialize
*  py-asyncpg
*  py-bibtexparser
*  py-clarabel
*  py-cloudpathlib
*  py-coolname
*  py-cuda-core
*  py-cuda-pathfinder
*  py-curryreader
*  py-deepmerge
*  py-docket
*  py-elecsolver
*  py-fakeredis
*  py-fastobo
*  py-gest-api
*  py-h3
*  py-hdf5plugin
*  py-heavyball
*  py-highspy
*  py-igwn-auth-utils
*  py-imagecorruptions-imaug
*  py-imaug
*  py-jinja2-humanize-extension
*  py-key-value-aio
*  py-langchain-core
*  py-langchain-protocol
*  py-langgraph
*  py-langgraph-checkpoint
*  py-langgraph-prebuilt
*  py-langgraph-sdk
*  py-leidenalg
*  py-logomaker
*  py-lupa
*  py-memelite
*  py-mmengine
*  py-modisco
*  py-olmoearth-pretrain-minimal
*  py-openai-whisper
*  py-opentelemetry-api
*  py-opentelemetry-exporter-prometheus
*  py-opentelemetry-instrumentation
*  py-opentelemetry-sdk
*  py-opentelemetry-semantic-conventions
*  py-ormsgpack
*  py-pathlib-abc
*  py-peft
*  py-pelicanfs
*  py-pendulum
*  py-pipcl
*  py-plaid
*  py-prefect
*  py-psims
*  py-pycgns
*  py-pyevtk
*  py-pyfive
*  py-pylibjpeg-openjpeg
*  py-pymupdf
*  py-pymupdf-fonts
*  py-pynumpress
*  py-pyrodigal-gv
*  py-pyrometheus
*  py-pyspod
*  py-pyteomics
*  py-pytest-reportlog
*  py-pytest-retry
*  py-python-discovery
*  py-python-mumps
*  py-pytokens
*  py-pywinpty
*  py-rachis
*  py-rassumfrassum
*  py-rfc3987-syntax
*  py-safe-netrc
*  py-scitokens
*  py-smolagents
*  py-snakemake-storage-plugin-pelican
*  py-spectrum-utils
*  py-sphinx-github-changelog
*  py-tf2onnx
*  py-timezonefinder
*  py-uuid-utils
*  py-uv-build
*  py-uv-dynamic-versioning
*  py-webdavclient3
*  py-whenever
*  py-zensical
*  pyrefly
*  r-bench
*  r-d3r
*  r-pepxmltab
*  r-profmem
*  r-s7
*  r-shinyfiletree
*  rocprofiler-compute-viewer
*  roounfold
*  sage
*  saltfm
*  sfml
*  shtns
*  syclomatic
*  talosctl
*  tofu-ls
*  trng
*  turbovnc
*  velero

### Removed packages

*  salt

# Spack packages v2026.03.0

The 2026.03.0 release of the spack packages is released out of phase from
the Spack tool release. This release is meant to bring new packages and
package version updates and deprecations that are not made available via
backports to previous releases.

## Spack version compatibility

This release continues to use the v2.2 Package API. This is the Package API
version used by the Spack v1.0.0 release. Any Spack version 1.0.0 or newer
is compatible with this release of the packages repo.

This release was tested against Spack v1.2.0.dev0 (96cae55e9b09e12cf82326541b020a06f372deb4)
and the environments used to generate the binary caches use new features 
that will be part of the Spack 1.2 release. The binary caches themselves are
compatible with any Spack v1.0.0 or newer (any Spack that supports the v3
URL build cache layout), but the environments used to generate them
cannot be reconcretized with any existing Spack release, and require the
`develop` branch.

See the [Package API
Documentation](https://spack.readthedocs.io/en/latest/package_api.html)
for full details on package versioning and compatibility.

## Package statistics

There are now 8752 packages in the spack-packages builtin repo. This
is up from 8615 in the previous release.

## New and removed packages

This release contains a number of deprecations to address CVEs in a number
of projects, notably those related to AI stacks. These deprecated versions
will be removed in the following release.

In addition to new deprecations, all package versions deprecated prior to
the v2025.11.0 release have been removed with a few exceptions.

| Package    | Reason                                                            |
| ---------- | ----------------------------------------------------------------- |
| VTK        | 8.2 for VisIt compatibility                                       |
| Flecsi     | maintainer request (#3573)                                        |
| Fenics UFL | Older versions needed to continue building other Fenics libraries |

### New packages

*  4ti2
*  alsa-plugins
*  amg4psblas
*  aocl-dlp
*  aotriton-llvm
*  arm-kernels
*  atfl
*  autossh
*  cabana-pd
*  cargo-c
*  civetweb
*  claude-code
*  codee
*  csvtk
*  deepmdkit
*  eccodes-cosmo-resources
*  exactextract
*  fastq-scan
*  fflas-ffpack
*  fvtkhdf
*  ggml
*  gomplate
*  hipdnn
*  koliop
*  libbeef
*  llama-cpp
*  lrose-core
*  maqao
*  mathic
*  mathicgb
*  memtailor
*  meshoptimizer
*  mimic-mcl
*  mojitos
*  mpsolve
*  msolve
*  mui
*  nep
*  normaliz
*  nq
*  pueue
*  py-albucore
*  py-antipickle
*  py-apache-tvm-ffi
*  py-authlib
*  py-b2luigi
*  py-chai-lab
*  py-chemiscope
*  py-codecarbon
*  py-codechecker
*  py-dcmstack
*  py-deisa
*  py-deisa-core
*  py-deisa-dask
*  py-derivative
*  py-diagnostic
*  py-eigenpy
*  py-fief-client
*  py-gemmi
*  py-heudiconv
*  py-ihm
*  py-intake
*  py-intake-esm
*  py-itables
*  py-kerchunk
*  py-language-data
*  py-librt
*  py-lightpipes
*  py-llama-cpp-python
*  py-marisa-trie
*  py-mdahole2
*  py-mendeleev
*  py-metatrain
*  py-modelcif
*  py-mui4py
*  py-nvidia-nvcomp
*  py-nvidia-physicsnemo
*  py-p2j
*  py-pandera
*  py-pathsimanalysis
*  py-pmtiles
*  py-proxystore
*  py-pycryptodomex
*  py-pylibjpeg-libjpeg
*  py-pylibjpeg-rle
*  py-pyroaring
*  py-pysindy
*  py-pytest-cmake
*  py-pytest-socket
*  py-python-docx
*  py-pytuq
*  py-pyvips
*  py-rio-pmtiles
*  py-roman-numerals
*  py-sarif-tools
*  py-sdnotify
*  py-snakemake-interface-logger-plugins
*  py-snakemake-interface-scheduler-plugins
*  py-snakemake-storage-plugin-rucio
*  py-sphericart
*  py-sphericart-torch
*  py-sphinxcontrib-tikz
*  py-supermercado
*  py-textual-fspicker
*  py-tmtools
*  py-torch-c-dlpack-ext
*  py-torch-spex
*  py-trame-common
*  py-trame-vtk
*  py-trame-vuetify
*  py-trl
*  py-ty
*  py-types-geopandas
*  py-types-pyyaml
*  py-types-shapely
*  py-types-tqdm
*  py-typing-inspection
*  py-uqinn
*  py-validate-pyproject
*  py-versioningit
*  py-waterdynamics
*  py-wigners
*  py-yt-dlp
*  py-yt-dlp-ejs
*  r-bayesfactor
*  r-contfrac
*  r-elliptic
*  r-ggpattern
*  r-gridpattern
*  r-hypergeo
*  r-shinywidgets
*  rank-run
*  realm
*  s5cmd
*  shadowenv
*  starship
*  units-llnl
*  xictools
*  yamlfmt

### Removed packages

* salome-med
* scorec-core

# Spack packages v2025.11.0

The 2025.11.0 release of the spack packages is released in conjunction
with the Spack 1.1.0 release.  You can read about the [Spack 1.1
release here](https://github.com/spack/spack/releases/v1.1.0).

## Spack package API version

This release uses Package API v2.4. We are guaranteeing that any Spack
release v1.x from v1.1.0 onwards will be backward compatible with
Package API v.2.4 -- i.e., it can execute code from packages in this
release.

See the [Package API
Documentation](https://spack.readthedocs.io/en/latest/package_api.html)
for full details on package versioning and compatibility.

## Package statistics

There are now 8611 packages in the spack-packages builtin repo. This
is up from 8499 in the previous release.

## New and removed packages

All package versions deprecated prior to the 2025.07 release have been
removed, as have all versions that are unusable without versions
deprecated by that time, with the exception of deprecated versions of
the `gcc` package.

All packages for which all versions were removed were removed from the repo.

### New packages

* alpscore
* aretomo
* aretomo2
* babeltrace2
* cohomcalg
* cpptrace
* croc
* cublasmp
* cufftmp
* cusolvermp
* cusparselt
* ddc
* deno
* dolfinx-mpc
* dplasma
* elastix
* erf
* fairroot
* fairsoft-bundle
* fairsoft-config
* fastplong
* frobby
* fwq
* geany
* givaro
* glib-bootstrap
* go-sh
* green-mbpt
* green-seet
* gribjump
* gspell
* hsa-amd-aqlprofile
* imod
* jonquil
* just
* kenlm
* kynema
* libftdi
* libgee
* libgit2-glib
* libhandy
* libmetatensor
* libmetatensor-torch
* libmetatomic-torch
* mamba
* model-angelo
* mozjs
* mscclpp
* mstore
* nvidia-container-toolkit
* openfpgaloader
* padicotm
* pbzip2
* pioman
* podman-compose
* puk
* pukabi
* py-acres
* py-adios4dolfinx
* py-apebench
* py-app-model
* py-autoreject
* py-backports-tarfile
* py-bidict
* py-bids-validator-deno
* py-bidsschematools
* py-binary
* py-biosppy
* py-blake3
* py-cachey
* py-cbor2
* py-choreographer
* py-coherent-licensed
* py-courlan
* py-cramjam
* py-crc32c
* py-cuda-bindings
* py-dask-awkward
* py-dask-histogram
* py-dask-jobqueue
* py-dataproperty
* py-datatrove
* py-dolfinx-mpc
* py-eval-type-backport
* py-evaluate
* py-exponax
* py-fasttext-numpy2-wheel
* py-faust-cchardet
* py-flexcache
* py-flexparser
* py-freetype-py
* py-google-cloud-bigquery
* py-gpaw-data
* py-gromacswrapper
* py-hf-xet
* py-hsluv
* py-htmldate
* py-imutils
* py-in-n-out
* py-inscriptis
* py-ipython-pygments-lexers
* py-jaraco-context
* py-json-tricks
* py-justext
* py-lil-aretomo
* py-logistro
* py-magicgui
* py-makefun
* py-mbstrdecoder
* py-mdocfile
* py-metatensor-core
* py-metatensor-learn
* py-metatensor-operations
* py-metatensor-torch
* py-metatomic-torch
* py-microsoft-aurora
* py-morphosamplers
* py-mumps4py
* py-napari
* py-napari-console
* py-napari-plugin-engine
* py-napari-plugin-manager
* py-napari-svg
* py-nh3
* py-npe2
* py-numbagg
* py-numkit
* py-numpy-indexed
* py-nvidia-nvimagecodec
* py-nvidia-nvjpeg2k
* py-nvidia-nvtiff
* py-opencv-python
* py-paho-mqtt
* py-pathvalidate
* py-pdequinox
* py-peakutils
* py-psygnal
* py-pyahocorasick
* py-pyclibrary
* py-pyconify
* py-pydantic-compat
* py-pygrib
* py-pypinfo
* py-pypistats
* py-pysmiles
* py-pytablewriter
* py-pytest-memray
* py-relion
* py-relion-blush
* py-relion-classranker
* py-rouge-score
* py-scifem
* py-scikit-matter
* py-setuptools-reproducible
* py-simple-slurm
* py-simsimd
* py-snakeviz
* py-starfile
* py-stringzilla
* py-tabledata
* py-tcolorpy
* py-textual-plotext
* py-tilelang
* py-tinyrecord
* py-tld
* py-torchtoolbox
* py-trafilatura
* py-trainax
* py-typepy
* py-universal-pathlib
* py-vermouth-martinize
* py-vesin
* py-vispy
* py-warcio
* py-xcdat
* py-xgcm
* quest
* r-reformulas
* regenie
* repeatafterme
* ruby-charlock-holmes
* sandia-micro-benchmarks
* scorecard
* shred
* spack-configs-facilities
* spack-configs-tools-sdk
* tcl-bwidget
* tcl-togl
* tempestextremes
* terminalimageviewer
* topaz-3dem
* topcom
* torch-scatter
* tsne-cuda
* xcrysden*

### Removed packages

* apcomp
* autofact
* bcl2fastq2
* blast-legacy
* compiz
* cupla
* ddt
* dray
* exa
* examinimd
* gconf
* geoip
* grandr
* grib-api
* ip2
* kokkos-kernels-legacy
* kokkos-legacy
* lbzip2
* libuuid
* melissa-api
* memsurfer
* micromamba
* miniaero
* miniconda2
* mongodb
* mvapich2-gdr
* mvapich2x
* oce
* openturbine
* paraver
* parquet-cpp
* perl-alien-svn
* py-azure-cli
* py-azureml-automl-core
* py-azureml-core
* py-azureml-dataprep
* py-azureml-dataprep-native
* py-azureml-dataprep-rslex
* py-azureml-dataset-runtime
* py-azureml-pipeline
* py-azureml-pipeline-core
* py-azureml-pipeline-steps
* py-azureml-sdk
* py-azureml-telemetry
* py-azureml-train
* py-azureml-train-automl-client
* py-azureml-train-core
* py-azureml-train-restclients-hyperdrive
* py-cylc-uiserver
* py-deepsig
* py-dlio-profiler-py
* py-gdbgui
* py-graphene-tornado
* py-haphpipe
* py-motor
* py-mysqldb1
* py-nibetaseries
* py-ninja
* py-nistats
* py-ocp-models
* py-pydv
* py-pyside
* py-rq
* py-sanic
* py-shiboken
* py-sierrapy
* py-xrootd-pyfs
* qbank
* r-kegg-db
* shortbred
* singularity-legacy
* sollve
* sparrow
* supernova
* testdfsio
* virtuoso
* votca-csg
* votca-csg-tutorials
* votca-csgapps
* votca-ctp
* votca-tools
* votca-xtp
* xsdk-examples


# Spack Packages v2025.07.0

This is the initial release of the Spack package repository as its own project, separate from the core Spack tool.

## Package API version

Starting with Spack `v1.0`, the [Spack Package API](https://spack.readthedocs.io/en/latest/package_api.html) is separately versioned from Spack.

This release uses Package API `v2.2`. We are guaranteeing that any Spack `v1.x` release will be backward compatible with Package API `v.2.2` -- i.e., it can execute code from packages in this release.

See the [Package API Documentation](https://spack.readthedocs.io/en/latest/package_api.html) for full details
on package versioning and compatibility. The high level details are:

1. The `spack.package` Python module defines the Package API;
2. The Package API *minor version* is incremented when new functions or classes are exported from `spack.package`; and
3. The major version is incremented when functions or classes are removed or have breaking changes to their signatures (a rare occurrence).

This independent versioning allows package authors to utilize new Spack features without waiting for a new Spack release.

## Major changes from the `builtin` repository as it existed within Spack core
- Spack packages are defined in this repo;
- Spack build system classes are defined in this repo, in the `spack_repo.builtin.build_systems` module (previously in core in the `spack.build_systems` module).
- The structure of v2.x Spack repositories has changed. Directory names are now normalized so they are valid Python modules. Previously, directory names could contain hyphens and were not understood by editors and Python tooling. Now the naming scheme is:
  - `py-numpy/package.py` -> `py_numpy/package.py` (hyphen is replaced by underscore)
    - `7zip/package.py` -> `_7zip/package.py` (leading digits are now preceded by an underscore)
      - `pass/package.py` -> `_pass/package.py` (reserved keywords are preceded by an underscore)

## Spack version 1.0

Further information about new features and changes to packages since the `v0.23` release can be found in the [Spack v1.0.0 release notes](https://github.com/spack/spack/releases/tag/v1.0.0).
