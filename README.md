# SIREN-data

Data files for [SIREN](https://github.com/Harvard-Neutrino/SIREN): detector
geometries, flux tables, generator inputs, and cross-section splines.

## Directory structure

```
detectors/<program>/<version>/   -- detector geometry files
fluxes/<beam>/<version>/         -- flux tables
processes/<model>/<version>/     -- interaction-generator data
xsec/<model>/<version>/          -- cross-section splines
```

## Current contents

### detectors/SBN/v1/

GDML geometry files for the Fermilab Short-Baseline Neutrino program.
Used by `load_detector("SBN", detector=...)` in SIREN.

| File | Description | Upstream source |
|------|-------------|-----------------|
| `BNB/BooNE_50m.gdml` | BNB beamline geometry | [SBNSoftware/G4BNB](https://github.com/SBNSoftware/G4BNB/blob/master/geometry/BooNE_50m.gdml) |
| `NuMI/numi_ME_g4export_2026-09-17.gdml` | NuMI beamline, ME / NOvA configuration (Geant4 export) | [TAMU-Neutrino/g4numi](https://github.com/TAMU-Neutrino/g4numi); see the [NuMI README](detectors/SBN/v1/NuMI/README.md) |
| `ICARUS/icarus_refactored_nounderscore_20230918_nowires.gdml` | ICARUS | [SBNSoftware/icarusalg](https://github.com/SBNSoftware/icarusalg/blob/develop/icarusalg/Geometry/gdml/icarus_refactored_nounderscore_20230918_nowires.gdml) |
| `SBND/sbnd_v02_06.gdml` | SBND detector | [SBNSoftware/sbndcode](https://github.com/SBNSoftware/sbndcode/blob/develop/sbndcode/Geometry/gdml/sbnd_v02_06.gdml) |
| `MiniBooNE/miniboone_enclosure_2026-12-27.gdml` | MiniBooNE tank, vault, entrance and overburden | Written by a script in the same folder; see the [MiniBooNE README](detectors/SBN/v1/MiniBooNE/README.md) |
| `MicroBooNE/microboonev12_nowires.gdml` | MicroBooNE detector and LArTF building (production geometry, wires omitted) | [uboone/ubcore](https://github.com/uboone/ubcore/blob/03c0bb064f1d30ab0e90380a4cfe2bdc42cd9045/ubcore/Geometry/gdml/microboonev12_nowires.gdml) |

### processes/MarleyCrossSection/MarleyCrossSection-v2.0/

MARLEY v2.0.0 current and backwards-compatible v1 reaction, CRPA response,
mass, spin-parity, charge-radius, nuclear-structure, and logger inputs used by
SIREN's `MarleyCrossSection-v1.0` and `MarleyCrossSection-v2.0` resources. The
files are distributed as one
SHA-256-pinned xz-compressed tar archive so SIREN can fetch the complete,
internally consistent data bundle in a single download. See the directory
README for exact provenance and archive contents.
