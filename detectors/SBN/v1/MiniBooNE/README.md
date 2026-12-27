# MiniBooNE detector geometry

## miniboone_enclosure_2026-12-27.gdml

Describes the steel tank with mineral oil, optical barrier, access portal and
legs, the concrete vault, the room above it, the entrance corridor, the utility
pit and the earth overburden. Used by `load_detector("SBN", detector="MiniBooNE")` in
SIREN. The phototubes, the overflow tank and the equipment are left out.

The frame has its origin at the tank center, x to beam left, y up and z along
the beam. SIREN places the origin at BNB (0, 1.89614, 541.34) m.

### Source

`make_miniboone_gdml.py` in this folder writes the file. Its comments give the
published source of most dimensions and mark the assumed ones.

- MiniBooNE Technical Design Report, FERMILAB-TM-2207, with its scaled drawings
- MiniBooNE detector paper, NIM A 599 (2009) 28, arXiv:0806.4201
- Soil: FERMILAB-TM-2083, Tables 1 and 2

Two published values disagree with the ones used:

| | Used | Other value |
|---|---|---|
| Vault inner diameter | 49 ft, from the two scaled drawings | 45 ft, in the text of both documents |
| Mean thickness of the tank wall | 0.447 inch, shell of 41.7 t | shell of about 37 t in the detector paper |

### Ground

The file is complete by itself: the volume `vol_mb_ground` is soil from the
bedrock up to 6.4733 m above the tank center. The assembly `mb_building` holds
everything else. SIREN loads only `mb_building` and supplies its own ground.

The overburden reaches down to the bottom of the corridor floor, at 6.10 m. It
therefore meets a ground at any level above 6.10 m.

The soil has the density and composition of `env_GlacialTill` in SIREN. If
those change, this file must be written again.

### sha256

`a0e8e114bcfe61a622da5b1eb6fe5eff43e8c02762285831c5018565869d6665`
