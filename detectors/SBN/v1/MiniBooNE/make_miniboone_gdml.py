"""Write the GDML description of the MiniBooNE detector and its enclosure.

Usage: python make_miniboone_gdml.py   (reads miniboone_phototubes.txt)

Lengths are in meters. The frame has its origin at the tank center, x to beam
left, y up and z along the beam. Names ending in _Y are heights in this frame.

Sources cited in the comments:
  TDR      MiniBooNE Technical Design Report, FERMILAB-TM-2207
  DP       detector paper, arXiv:0806.4201
  drawing  scaled section of the enclosure, TDR Fig. 3.3, good to about 5 cm
  Lay      M. D. Lay, NIM A 383 (1996) 485: the R1408 phototube
  thesis   S. Ouedraogo, Louisiana State University, 2008
"""

import numpy as np

TUBE_TABLE = "miniboone_phototubes.txt"
OUTPUT = "miniboone_enclosure_v1.gdml"

INCH = 0.0254
FOOT = 0.3048

# Tank and access portal (TDR Fig. 3.4, 3.6 and 4.8).
TANK_INNER_R = 240.0 * INCH
TANK_WALL = 0.447 * INCH          # average; the shell of about 37 t in DP gives 1.0 cm
PORTAL_INNER_R = 4.0 * FOOT
PORTAL_TOP_Y = np.sqrt(TANK_INNER_R**2 - PORTAL_INNER_R**2) + 39.25 * INCH
PORTAL_WALL = 0.010               # assumed
PORTAL_BOTTOM_Y = 5.90            # start of the portal solids, inside the sphere
OIL_LEVEL_Y = 6.56                # nitrogen above
OIL_DENSITY = 0.845               # g/cm3, DP Table 1

# Hoops that carry the barrier: aluminium tubes at 15 polar angles above the
# equator and 15 below (TDR Table 4.3).
HOOP_SPHERE_R = 5.771
HOOP_TUBE_R = 1.0 * INCH
HOOP_TUBE_WALL = 0.125 * INCH     # assumed
HOOP_POLAR_DEG = 8.4375 + 5.625 * np.arange(30)

# Optical barrier: panels inside the hoops, with a 1/16 inch strip in between
# (TDR Sec. 4.2).
PANEL_THICKNESS = INCH / 16.0
BARRIER_OUTER_R = HOOP_SPHERE_R - HOOP_TUBE_R - INCH / 16.0
BARRIER_INNER_R = BARRIER_OUTER_R - PANEL_THICKNESS

# White panel under the oil surface in the portal (TDR Fig. 4.8).
WHITE_PANEL_Y = PORTAL_TOP_Y - 34.125 * INCH
WHITE_PANEL_R = 1.15              # assumed

# Phototubes. Both types, R5912 and R1408, get the outline of the R5912 data
# sheet: an ellipsoid for the bulb, and a neck. The bulb of the R1408 agrees
# with it within 1.2 mm.
BULB_R = 0.101                    # half width
BULB_DEPTH = 0.075                # from the widest circle to the apex
NECK_R = 0.04225
GLASS_LENGTH = 0.22               # apex to the end of the neck
GLASS_THICKNESS = 0.003           # Lay; taken for the R5912 as well
BASE_COATING = 0.002              # around neck and base, assumed
BASE_LENGTH = 0.03                # assumed

# Mounting of a pair of veto tubes (TDR Fig. 4.7): each bulb rests on an
# aluminium ring, a block joins the rings, and a strut points to the wall.
# Assumed: the tubes look horizontally, in opposite directions.
VETO_PAIR_SPACING = 8.25 * INCH   # between the ring axes
VETO_RING_LENGTH = 2.0 * INCH
VETO_RING_INNER_R = 2.75 * INCH
VETO_RING_OUTER_R = 3.25 * INCH
VETO_RING_GAP = 0.0005            # between bulb and ring
VETO_BLOCK_HEIGHT = 3.0 * INCH
VETO_STRUT_R = 0.375 * INCH
VETO_STRUT_END = 6.715 * INCH     # from the center of the pair

# Calibration flasks filled with a suspension of silica in water, and a bare
# optical fiber that comes down from the barrier (DP Table 5).
FLASK_CENTERS = [(-0.003, -0.041, 0.015), (1.449, 0.961, -1.264),
                 (0.017, -0.008, 0.837), (-0.800, 2.039, -0.241)]
FLASK_R = 0.05
FLASK_WALL = 0.002                # assumed
FIBER_END = (0.820, 5.400, 0.650)
FIBER_R = 0.0001                  # TDR Sec. 5.5

# Scintillator cubes, each in an aluminium box that hangs from a rod: center
# and side (thesis Table 2.3; DP Table 6 has all but the sixth).
CUBES = [((-0.186, 3.712, 0.592), 2.0 * INCH), ((0.408, 1.702, 0.445), 3.0 * INCH),
         ((0.408, 2.739, 0.445), 2.0 * INCH), ((0.156, 5.117, -0.576), 2.0 * INCH),
         ((-0.608, 5.407, 0.151), 2.0 * INCH), ((-0.452, 5.381, -0.369), 2.0 * INCH),
         ((0.579, 4.715, -0.135), 2.0 * INCH)]
BOX_CLEARANCE_SIDE = INCH / 16.0  # between cube and box
BOX_CLEARANCE_HEIGHT = 0.125 * INCH
BOX_WALL = 0.125 * INCH
BOX_FLANGE_OVERHANG = 0.5 * INCH
BOX_PLATE = 0.188 * INCH          # thickness of the flange, and of the lid
ROD_R = 0.25 * INCH
ROD_GAP = 0.001                   # free space at the upper end of rods and fiber

# Muon tracker above the portal: two pairs of layers of scintillator strips. In
# each pair the lower layer measures x and the upper one z (TDR Sec. 5.3; order,
# pitch of the top strips and heights assumed).
STRIP_THICKNESS = 0.0159
LAYER_HEIGHT = 1.0 * INCH
TRACKER = {  # strips per layer, width, length, pitch, height above the portal
    "bottom": (28, 0.06, 1.70, 0.85 / 14.0, 0.0),
    "top": (23, 0.10, 2.28, 0.101, 1.0),
}

# Six steel legs from the floor to the equator (TDR Fig. 3.3, 4.4).
LEG_AXIS_R = 5.94
LEG_R = 0.365
LEG_WALL = 0.008
LEG_FIRST_AZIMUTH_DEG = 20.0      # from +z towards +x, sense assumed

# Vault and the room above it.
VAULT_INNER_R = 24.5 * FOOT       # drawing and TDR Fig. 3.7; the TDR text and DP give 22.5 ft
VAULT_WALL = 1.5 * FOOT           # TDR Sec. 3.2.1
VAULT_HEIGHT = 43.0 * FOOT        # TDR Sec. 3.2.1
FLOOR_TOP_Y = -7.07               # drawing
FLOOR_SLAB = 0.99                 # drawing
CEILING_SLAB = 0.31               # drawing
CEILING_HOLE_R = 1.50             # opening for the portal, assumed
ROOM_HEIGHT = 3.66                # drawing
ROOM_WALL = 0.30                  # drawing
ROOF_SLAB = 0.79                  # drawing
ROOF_R = 8.25                     # drawing

# Earth overburden: a truncated cone around the tank axis and an equal one
# shifted towards the entrance (drawing). Both reach down to the bottom of the
# corridor floor, so that they meet a ground at any level above it.
BERM_TOP_Y = 12.08
BERM_TOP_R = 7.70
BERM_SLOPE = 2.0                  # horizontal over vertical
BERM_ENTRANCE_SHIFT = 2.97

# Entrance corridor (drawing and TDR Fig. 3.7). Lengths along the corridor are
# distances from the tank axis.
ENTRANCE_AZIMUTH_DEG = 230.7      # from +z towards +x, TDR Fig. 3.2
CORRIDOR_HALF_WIDTH = 2.06        # inside
CORRIDOR_WALL = 0.37
CORRIDOR_END = 15.00              # outer face of the end wall
CORRIDOR_END_WALL = 0.32
CORRIDOR_ROOF_SLAB = 0.35
CORRIDOR_FLOOR_BOTTOM_Y = 20.0 * FOOT

# Utility pit under the corridor floor (drawing and TDR Fig. 3.7). Left and
# right are those of TDR Fig. 3.7, taken as a view from above.
PIT_NEAR, PIT_FAR = 9.71, 14.27
PIT_LEFT, PIT_RIGHT = -0.29, 1.71
PIT_WALL = 0.25
PIT_FLOOR_Y = 3.92
FOOTING_NEAR, FOOTING_FAR = 8.82, 16.08
FOOTING_SIDE = 0.63               # beyond the pit walls, assumed
FOOTING_THICKNESS = 0.54

# Nominal ground: soil down to the bedrock. It is a separate volume, so that a
# site model can load the building alone and supply its own ground.
GROUND_Y = 6.4733                 # ground level of the SBN site model in SIREN
GROUND_BOTTOM_Y = GROUND_Y - 20.0
GROUND_R = 25.0


def polycone(name, planes):
    """Return a solid of revolution from (z, inner radius, outer radius)."""
    zplanes = "\n".join(f'      <zplane z="{z:.9f}" rmin="{rmin:.9f}" rmax="{rmax:.9f}"/>'
                        for z, rmin, rmax in planes)
    return (f'    <polycone name="{name}" lunit="m" aunit="deg" startphi="0" deltaphi="360">\n'
            f'{zplanes}\n    </polycone>')


def tube(name, rmin, rmax, length):
    return (f'    <tube name="{name}" lunit="m" aunit="deg" rmin="{rmin:.9f}" rmax="{rmax:.9f}" '
            f'z="{length:.9f}" startphi="0" deltaphi="360"/>')


def box(name, x, y, z):
    return f'    <box name="{name}" lunit="m" x="{x:.9f}" y="{y:.9f}" z="{z:.9f}"/>'


def detector_parts():
    """Return the GDML of the parts inside the tank and of the muon tracker.

    The result is (solids, volumes, placements). placements holds the lines for
    each mother volume: "main_oil", "veto_oil" and "hall_air".
    """
    solids, volumes = [], []
    placements = {"main_oil": [], "veto_oil": [], "hall_air": []}

    def volume(name, material, daughter=None):
        """Add a volume. daughter is (name, y) of a volume placed inside at height y."""
        inside = ""
        if daughter:
            child, y = daughter
            inside = (f'<physvol name="pv_{child}"><volumeref ref="vol_{child}"/>'
                      f'<position unit="m" x="0" y="{y:.9f}" z="0"/></physvol>')
        volumes.append(f'    <volume name="vol_{name}"><materialref ref="{material}"/>'
                       f'<solidref ref="{name}"/>{inside}</volume>')

    def place(mother, name, child, position, axis=(0.0, 0.0, 1.0), side=(1.0, 0.0, 0.0)):
        """Place a volume so that its z looks along axis and its x along side.

        All arguments are in the detector frame. For a round volume side has no
        effect. GDML takes the inverse rotation, Rz Ry Rx, which turns axis to z.
        """
        if mother == "hall_air":  # its frame has z up
            position, axis, side = ((v[0], -v[2], v[1]) for v in (position, axis, side))
        across = np.cross(axis, side)
        angles = np.degrees([np.arctan2(axis[1], axis[2]), np.arcsin(-axis[0]), np.arctan2(across[0], side[0])])
        placements[mother].append(
            f'      <physvol name="pv_{name}"><volumeref ref="vol_{child}"/>'
            f'<position unit="m" x="{position[0]:.9f}" y="{position[1]:.9f}" z="{position[2]:.9f}"/>'
            f'<rotation unit="deg" x="{angles[0]:.9f}" y="{angles[1]:.9f}" z="{angles[2]:.9f}"/></physvol>')

    def upright_cylinder(mother, name, material, radius, x, z, bottom, top):
        solids.append(tube(name, 0.0, radius, top - bottom))
        volume(name, material)
        place(mother, name, name, (x, 0.5 * (bottom + top), z), axis=(0.0, 1.0, 0.0))

    def below_barrier(radius, x, z):
        """Return the height at which an upright cylinder ends inside the barrier."""
        return np.sqrt(BARRIER_INNER_R**2 - (np.hypot(x, z) + radius)**2) - ROD_GAP

    # Hoops and white panel.
    for k, polar in enumerate(np.radians(HOOP_POLAR_DEG), start=1):
        solids.append(f'    <torus name="mb_hoop_{k}" lunit="m" aunit="deg" startphi="0" deltaphi="360" '
                      f'rmin="{HOOP_TUBE_R - HOOP_TUBE_WALL:.9f}" rmax="{HOOP_TUBE_R:.9f}" '
                      f'rtor="{HOOP_SPHERE_R * np.sin(polar):.9f}"/>')
        volume(f"mb_hoop_{k}", "MB_ALUMINIUM")
        place("veto_oil", f"mb_hoop_{k}", f"mb_hoop_{k}", (0.0, HOOP_SPHERE_R * np.cos(polar), 0.0),
              axis=(0.0, 1.0, 0.0))
    upright_cylinder("veto_oil", "mb_white_panel", "MB_ALUMINIUM", WHITE_PANEL_R, 0.0, 0.0,
                     WHITE_PANEL_Y - 0.5 * PANEL_THICKNESS, WHITE_PANEL_Y + 0.5 * PANEL_THICKNESS)

    # One phototube: glass with vacuum inside, and the base. The origin is the
    # center of the ellipsoid, and the apex is at z = BULB_DEPTH.
    neck_end = BULB_DEPTH - GLASS_LENGTH

    def bulb_with_neck(name, width, depth, neck_r, neck_bottom):
        neck_top = -depth * np.sqrt(1.0 - (neck_r / width)**2)
        overlap = 0.005  # the neck starts inside the bulb
        solids.extend([
            f'    <ellipsoid name="{name}_bulb" lunit="m" ax="{width:.9f}" by="{width:.9f}" cz="{depth:.9f}" '
            f'zcut1="{neck_top:.9f}" zcut2="{depth:.9f}"/>',
            tube(f"{name}_neck", 0.0, neck_r, neck_top + overlap - neck_bottom),
            f'    <union name="{name}"><first ref="{name}_bulb"/><second ref="{name}_neck"/>'
            f'<position unit="m" x="0" y="0" z="{0.5 * (neck_top + overlap + neck_bottom):.9f}"/></union>'])
        return neck_top

    bulb_back = bulb_with_neck("mb_pmt_glass", BULB_R, BULB_DEPTH, NECK_R, neck_end)
    bulb_with_neck("mb_pmt_vacuum", BULB_R - GLASS_THICKNESS, BULB_DEPTH - GLASS_THICKNESS,
                   NECK_R - GLASS_THICKNESS, neck_end + GLASS_THICKNESS)
    # The base is solid behind the neck. Around the neck it is a coating that ends
    # 1 mm before the bulb.
    base_r = NECK_R + BASE_COATING
    solids.append(polycone("mb_pmt_base", [(neck_end - BASE_LENGTH, 0.0, base_r), (neck_end, 0.0, base_r),
                                           (neck_end, NECK_R, base_r), (bulb_back - 0.001, NECK_R, base_r)]))
    volume("mb_pmt_vacuum", "MB_VACUUM")
    volume("mb_pmt_glass", "MB_GLASS", ("mb_pmt_vacuum", 0.0))
    volume("mb_pmt_base", "MB_EPOXY")

    # Mounting of the veto tubes. The block has x along the tubes, y from ring to
    # ring and z outwards. It leaves 0.1 mm free between the rings.
    solids.extend([
        tube("mb_veto_ring", VETO_RING_INNER_R, VETO_RING_OUTER_R, VETO_RING_LENGTH),
        box("mb_veto_block", VETO_RING_LENGTH, VETO_PAIR_SPACING - 2.0 * VETO_RING_OUTER_R - 0.0001,
            VETO_BLOCK_HEIGHT),
        tube("mb_veto_strut", 0.0, VETO_STRUT_R, VETO_STRUT_END - 0.5 * VETO_BLOCK_HEIGHT)])
    for name in ("mb_veto_ring", "mb_veto_block", "mb_veto_strut"):
        volume(name, "MB_ALUMINIUM")

    # Distance from the center of a ring to the apex of the bulb that rests on it.
    ring_to_apex = (0.5 * VETO_RING_LENGTH + VETO_RING_GAP + BULB_DEPTH
                    + BULB_DEPTH * np.sqrt(1.0 - (VETO_RING_INNER_R / BULB_R)**2))
    pairs_seen = set()
    with open(TUBE_TABLE, encoding="utf-8") as table:
        tubes = [line.split() for line in table if not line.startswith("#")]
    for number, region, _, *coordinates in tubes:
        point = np.array(coordinates, dtype=float)
        outwards = point / np.linalg.norm(point)
        if region == "main":
            apex, axis = point, -outwards
        else:
            # Horizontal direction along the wall; at the poles, where it is
            # not defined, x. The tube listed first is the upper one of the
            # pair and looks along it, the other one looks the opposite way.
            along = np.array([outwards[2], 0.0, -outwards[0]])
            along = np.array([1.0, 0.0, 0.0]) if np.allclose(along, 0.0) else along / np.linalg.norm(along)
            across = np.cross(outwards, along)
            first_of_pair = tuple(coordinates) not in pairs_seen
            pairs_seen.add(tuple(coordinates))
            axis = along if first_of_pair else -along
            ring = point + (0.5 if first_of_pair else -0.5) * VETO_PAIR_SPACING * across
            apex = ring + ring_to_apex * axis
            place("veto_oil", f"mb_veto_ring_{number}", "mb_veto_ring", ring, axis)
            if first_of_pair:
                strut = point + 0.5 * (0.5 * VETO_BLOCK_HEIGHT + VETO_STRUT_END) * outwards
                place("veto_oil", f"mb_veto_block_{number}", "mb_veto_block", point, outwards, along)
                place("veto_oil", f"mb_veto_strut_{number}", "mb_veto_strut", strut, outwards)
        for part in ("glass", "base"):
            place(f"{region}_oil", f"mb_{region}_pmt_{number}_{part}", f"mb_pmt_{part}", apex - BULB_DEPTH * axis, axis)

    # Flasks and fiber.
    solids.extend([f'    <orb name="mb_flask_filling" lunit="m" r="{FLASK_R - FLASK_WALL:.9f}"/>',
                   f'    <orb name="mb_flask" lunit="m" r="{FLASK_R:.9f}"/>'])
    volume("mb_flask_filling", "MB_LUDOX")
    volume("mb_flask", "MB_GLASS", ("mb_flask_filling", 0.0))
    for k, center in enumerate(FLASK_CENTERS, start=1):
        place("main_oil", f"mb_flask_{k}", "mb_flask", center)
    x, y, z = FIBER_END
    upright_cylinder("main_oil", "mb_fiber", "MB_QUARTZ", FIBER_R, x, z, y, below_barrier(FIBER_R, x, z))

    # Cubes. Each box is a body, open at the top, and one plate for the flange
    # (lower half) and the lid (upper half). The body has a wall only below, so
    # its center is half a wall lower than that of the cube.
    for side in (2.0 * INCH, 3.0 * INCH):
        size = f"{side / INCH:.0f}in"
        air_width, air_height = side + 2.0 * BOX_CLEARANCE_SIDE, side + 2.0 * BOX_CLEARANCE_HEIGHT
        body_width = air_width + 2.0 * BOX_WALL
        plate_width = body_width + 2.0 * BOX_FLANGE_OVERHANG
        solids.extend([
            box(f"mb_cube_{size}", side, side, side),
            box(f"mb_cube_air_{size}", air_width, air_height, air_width),
            box(f"mb_cube_body_{size}", body_width, air_height + BOX_WALL, body_width),
            box(f"mb_cube_plate_{size}", plate_width, 2.0 * BOX_PLATE, plate_width),
            f'    <union name="mb_cube_box_{size}"><first ref="mb_cube_body_{size}"/>'
            f'<second ref="mb_cube_plate_{size}"/>'
            f'<position unit="m" x="0" y="{0.5 * (air_height + BOX_WALL):.9f}" z="0"/></union>'])
        volume(f"mb_cube_{size}", "MB_SCINTILLATOR")
        volume(f"mb_cube_air_{size}", "MB_AIR", (f"mb_cube_{size}", 0.0))
        volume(f"mb_cube_box_{size}", "MB_ALUMINIUM", (f"mb_cube_air_{size}", 0.5 * BOX_WALL))
    for k, ((x, y, z), side) in enumerate(CUBES, start=1):
        place("main_oil", f"mb_cube_{k}", f"mb_cube_box_{side / INCH:.0f}in", (x, y - 0.5 * BOX_WALL, z))
        # The rod ends at the barrier, or at the box of a cube straight above.
        boxes_above = [y2 - 0.5 * side2 - BOX_CLEARANCE_HEIGHT - BOX_WALL - ROD_GAP
                       for (x2, y2, z2), side2 in CUBES if (x2, z2) == (x, z) and y2 > y]
        upright_cylinder("main_oil", f"mb_cube_rod_{k}", "MB_ALUMINIUM", ROD_R, x, z,
                         y + 0.5 * side + BOX_CLEARANCE_HEIGHT + BOX_PLATE,
                         min([below_barrier(ROD_R, x, z), *boxes_above]))

    # Muon tracker.
    for pair, (strips, width, length, pitch, height) in TRACKER.items():
        for layer, measured in enumerate("xz"):
            name = f"mb_tracker_{pair}_{measured}"
            y = PORTAL_TOP_Y + height + (layer + 0.5) * LAYER_HEIGHT
            size_x, size_z = (width, length) if measured == "x" else (length, width)
            solids.append(box(name, size_x, STRIP_THICKNESS, size_z))
            volume(name, "MB_SCINTILLATOR")
            for k in range(strips):
                offset = (k - 0.5 * (strips - 1)) * pitch
                place("hall_air", f"{name}_{k + 1}", name, (offset, y, 0.0) if measured == "x" else (0.0, y, offset))
    return solids, volumes, placements


def build_gdml():
    """Return the GDML text of the building, with the tank, and the ground.

    Volumes are nested: enclosure > hall air > tank > veto oil > optical
    barrier > main oil. The assembly mb_building holds the enclosure, the
    corridor, the utility pit and the overburden. The world holds this assembly
    and the ground.

    GDML cylinders and polycones lie along z. The building is therefore
    written in a frame with z up and rotated by 90 degrees about x when it is
    placed. The tank inside is rotated back.
    """
    upright = '<rotation unit="deg" x="90" y="0" z="0"/>'

    def sphere_with_portal(name, sphere_r, portal_r, portal_top):
        """Return a sphere joined to an upright cylinder that ends at portal_top."""
        center = 0.5 * (portal_top + PORTAL_BOTTOM_Y)
        return "\n".join([
            f'    <orb name="{name}_sphere" lunit="m" r="{sphere_r:.9f}"/>',
            tube(f"{name}_portal", 0.0, portal_r, portal_top - PORTAL_BOTTOM_Y),
            f'    <union name="{name}">',
            f'      <first ref="{name}_sphere"/><second ref="{name}_portal"/>',
            f'      <position unit="m" x="0" y="{center:.9f}" z="0"/>{upright}',
            '    </union>'])

    floor_bottom = FLOOR_TOP_Y - FLOOR_SLAB
    ceiling = FLOOR_TOP_Y + VAULT_HEIGHT
    room_floor = ceiling + CEILING_SLAB
    room_ceiling = room_floor + ROOM_HEIGHT
    roof_top = room_ceiling + ROOF_SLAB
    outer_r = VAULT_INNER_R + VAULT_WALL
    gas_top = PORTAL_TOP_Y - PORTAL_WALL

    def berm_r(y):
        return BERM_TOP_R + BERM_SLOPE * (BERM_TOP_Y - y)

    # Legs: upright pipes without the part inside the tank. A point (x, y, z)
    # of the detector frame is (x, -z, y) in the frame with z up.
    leg_solids, leg_volumes, leg_placements = [], [], []
    for k in range(6):
        azimuth = np.radians(LEG_FIRST_AZIMUTH_DEG + 60.0 * k)
        x = LEG_AXIS_R * np.sin(azimuth)
        y = -LEG_AXIS_R * np.cos(azimuth)
        z = 0.5 * FLOOR_TOP_Y
        leg_solids.append(
            f'    <subtraction name="mb_leg_{k + 1}">\n'
            f'      <first ref="mb_leg_pipe"/><second ref="mb_leg_cut"/>\n'
            f'      <position unit="m" x="{-x:.9f}" y="{-y:.9f}" z="{-z:.9f}"/>\n'
            f'    </subtraction>')
        leg_volumes.append(
            f'    <volume name="vol_mb_leg_{k + 1}"><materialref ref="MB_CARBON_STEEL"/>'
            f'<solidref ref="mb_leg_{k + 1}"/></volume>')
        leg_placements.append(
            f'      <physvol name="pv_mb_leg_{k + 1}"><volumeref ref="vol_mb_leg_{k + 1}"/>'
            f'<position unit="m" x="{x:.9f}" y="{y:.9f}" z="{z:.9f}"/></physvol>')

    # Entrance frame: x along the corridor away from the tank, y to the right in TDR Fig. 3.7,
    # z up. A turn about z gives the building frame.
    turn_deg = ENTRANCE_AZIMUTH_DEG - 90.0
    cos_turn, sin_turn = np.cos(np.radians(turn_deg)), np.sin(np.radians(turn_deg))

    def turned(v):
        """Return a point of the entrance frame in the building frame."""
        return np.array([cos_turn * v[0] - sin_turn * v[1], sin_turn * v[0] + cos_turn * v[1], v[2]])

    def xyz(v):
        return f'x="{v[0]:.9f}" y="{v[1]:.9f}" z="{v[2]:.9f}"'

    entrance_solids = []

    def entrance_box(name, x, y, z):
        """Add a box with the given limits and return its center."""
        entrance_solids.append(f'    <box name="{name}" lunit="m" x="{x[1] - x[0]:.9f}" y="{y[1] - y[0]:.9f}" '
                               f'z="{z[1] - z[0]:.9f}"/>')
        return np.array([0.5 * (x[0] + x[1]), 0.5 * (y[0] + y[1]), 0.5 * (z[0] + z[1])])

    def boolean(tag, name, first, second, position, turn=False):
        """Add a union or subtraction, with the second solid at position.

        The angle in a boolean solid rotates the solid itself. In a placed
        volume, GDML takes the inverse rotation.
        """
        rotation = f'<rotation unit="deg" x="0" y="0" z="{turn_deg:.9f}"/>' if turn else ""
        entrance_solids.append(f'    <{tag} name="{name}"><first ref="{first}"/><second ref="{second}"/>'
                               f'<position unit="m" {xyz(position)}/>{rotation}</{tag}>')

    # Corridor: concrete with air inside, cut off at the round enclosure.
    corridor_side = CORRIDOR_HALF_WIDTH + CORRIDOR_WALL
    corridor_roof = room_ceiling + CORRIDOR_ROOF_SLAB
    inside_room = 7.0  # start of the boxes, inside the round room
    corridor_center = entrance_box("mb_corridor_box", (inside_room, CORRIDOR_END),
                                   (-corridor_side, corridor_side), (CORRIDOR_FLOOR_BOTTOM_Y, corridor_roof))
    corridor_air_center = entrance_box("mb_corridor_air_box", (inside_room, CORRIDOR_END - CORRIDOR_END_WALL),
                                       (-CORRIDOR_HALF_WIDTH, CORRIDOR_HALF_WIDTH), (room_floor, room_ceiling))
    boolean("subtraction", "mb_corridor", "mb_corridor_box", "mb_enclosure", -corridor_center)
    boolean("subtraction", "mb_corridor_air", "mb_corridor_air_box", "mb_enclosure", -corridor_air_center)

    # Utility pit: concrete walls on a footing, with air inside.
    pit_center = entrance_box("mb_pit_walls", (PIT_NEAR - PIT_WALL, PIT_FAR + PIT_WALL),
                              (PIT_LEFT - PIT_WALL, PIT_RIGHT + PIT_WALL),
                              (PIT_FLOOR_Y, CORRIDOR_FLOOR_BOTTOM_Y))
    footing_center = entrance_box("mb_pit_footing", (FOOTING_NEAR, FOOTING_FAR),
                                  (PIT_LEFT - PIT_WALL - FOOTING_SIDE,
                                   PIT_RIGHT + PIT_WALL + FOOTING_SIDE),
                                  (PIT_FLOOR_Y - FOOTING_THICKNESS, PIT_FLOOR_Y))
    pit_air_center = entrance_box("mb_pit_air", (PIT_NEAR, PIT_FAR), (PIT_LEFT, PIT_RIGHT),
                                  (PIT_FLOOR_Y, CORRIDOR_FLOOR_BOTTOM_Y))
    boolean("union", "mb_utility_pit", "mb_pit_walls", "mb_pit_footing", footing_center - pit_center)

    # Overburden: two cones without the enclosure, the corridor and the open
    # cut in front of the door. The boxes to remove start below the cones, so
    # that no faces coincide.
    berm_bottom = CORRIDOR_FLOOR_BOTTOM_Y
    foot = BERM_ENTRANCE_SHIFT + berm_r(berm_bottom)
    entrance_solids.append(polycone("mb_berm_cone", [(berm_bottom, 0.0, berm_r(berm_bottom)),
                                                     (BERM_TOP_Y, 0.0, BERM_TOP_R)]))
    corridor_cut_center = entrance_box("mb_corridor_cut", (inside_room, CORRIDOR_END),
                                       (-corridor_side, corridor_side), (berm_bottom - 0.1, corridor_roof))
    entrance_cut_center = entrance_box("mb_entrance_cut", (CORRIDOR_END, foot + 0.1),
                                       (-corridor_side, corridor_side),
                                       (berm_bottom - 0.1, BERM_TOP_Y + 0.1))
    boolean("union", "mb_berm", "mb_berm_cone", "mb_berm_cone", turned((BERM_ENTRANCE_SHIFT, 0.0, 0.0)))
    boolean("subtraction", "mb_berm_around_enclosure", "mb_berm", "mb_enclosure", np.zeros(3))
    boolean("subtraction", "mb_berm_around_corridor", "mb_berm_around_enclosure", "mb_corridor_cut",
            turned(corridor_cut_center), turn=True)
    boolean("subtraction", "mb_overburden", "mb_berm_around_corridor", "mb_entrance_cut",
            turned(entrance_cut_center), turn=True)

    # Ground, without the parts of the building that reach into it.
    entrance_solids.append(polycone("mb_ground_block", [
        (GROUND_BOTTOM_Y, 0.0, GROUND_R), (floor_bottom, 0.0, GROUND_R),
        (floor_bottom, outer_r, GROUND_R), (GROUND_Y, outer_r, GROUND_R)]))
    boolean("subtraction", "mb_ground_around_corridor", "mb_ground_block", "mb_corridor_box",
            turned(corridor_center), turn=True)
    boolean("subtraction", "mb_ground_around_pit", "mb_ground_around_corridor", "mb_utility_pit",
            turned(pit_center), turn=True)
    boolean("subtraction", "mb_ground", "mb_ground_around_pit", "mb_overburden", np.zeros(3))

    part_solids, part_volumes, part_placements = detector_parts()

    solids = "\n".join([
        sphere_with_portal("mb_tank", TANK_INNER_R + TANK_WALL,
                           PORTAL_INNER_R + PORTAL_WALL, PORTAL_TOP_Y),
        sphere_with_portal("mb_veto_oil", TANK_INNER_R, PORTAL_INNER_R, OIL_LEVEL_Y),
        tube("mb_portal_gas", 0.0, PORTAL_INNER_R, gas_top - OIL_LEVEL_Y),
        f'    <orb name="mb_barrier" lunit="m" r="{BARRIER_OUTER_R:.9f}"/>',
        f'    <orb name="mb_main_oil" lunit="m" r="{BARRIER_INNER_R:.9f}"/>',
        tube("mb_leg_pipe", LEG_R - LEG_WALL, LEG_R, -FLOOR_TOP_Y),
        f'    <orb name="mb_leg_cut" lunit="m" r="{TANK_INNER_R + TANK_WALL + 0.0001:.9f}"/>',
        *leg_solids,
        # Floor, walls, ceiling and roof are one solid. The hall air inside it
        # joins the vault and the room.
        polycone("mb_enclosure", [(floor_bottom, 0.0, outer_r), (room_ceiling, 0.0, outer_r),
                                  (room_ceiling, 0.0, ROOF_R), (roof_top, 0.0, ROOF_R)]),
        polycone("mb_hall_air", [
            (FLOOR_TOP_Y, 0.0, VAULT_INNER_R), (ceiling, 0.0, VAULT_INNER_R),
            (ceiling, 0.0, CEILING_HOLE_R), (room_floor, 0.0, CEILING_HOLE_R),
            (room_floor, 0.0, outer_r - ROOM_WALL), (room_ceiling, 0.0, outer_r - ROOM_WALL)]),
        *entrance_solids,
        *part_solids,
        f'    <box name="mb_world" lunit="m" x="{2.0 * GROUND_R + 2.0:.9f}" '
        f'y="{2.0 * abs(GROUND_BOTTOM_Y) + 2.0:.9f}" z="{2.0 * GROUND_R + 2.0:.9f}"/>',
    ])

    def in_world(v):
        """Return a point of the building frame in the frame with y up."""
        return np.array([v[0], v[2], -v[1]])

    entrance_placements = "\n".join(
        f'      <physvol name="pv_{name}"><volumeref ref="vol_{name}"/>'
        f'<position unit="m" {xyz(in_world(turned(center)))}/>'
        f'<rotation unit="deg" x="90" y="0" z="{-turn_deg:.9f}"/></physvol>'
        for name, center in (("mb_corridor", corridor_center), ("mb_utility_pit", pit_center)))

    gas_center = 0.5 * (gas_top + OIL_LEVEL_Y)
    volumes = "\n".join([
        *part_volumes,
        '    <volume name="vol_mb_main_oil"><materialref ref="MINERAL_OIL"/><solidref ref="mb_main_oil"/>',
        *part_placements["main_oil"],
        '    </volume>',
        '    <volume name="vol_mb_barrier"><materialref ref="MB_ALUMINIUM"/><solidref ref="mb_barrier"/>',
        '      <physvol name="pv_mb_main_oil"><volumeref ref="vol_mb_main_oil"/></physvol>',
        '    </volume>',
        '    <volume name="vol_mb_veto_oil"><materialref ref="MINERAL_OIL"/><solidref ref="mb_veto_oil"/>',
        '      <physvol name="pv_mb_barrier"><volumeref ref="vol_mb_barrier"/></physvol>',
        *part_placements["veto_oil"],
        '    </volume>',
        '    <volume name="vol_mb_portal_gas"><materialref ref="MB_NITROGEN"/><solidref ref="mb_portal_gas"/></volume>',
        '    <volume name="vol_mb_tank"><materialref ref="MB_CARBON_STEEL"/><solidref ref="mb_tank"/>',
        '      <physvol name="pv_mb_veto_oil"><volumeref ref="vol_mb_veto_oil"/></physvol>',
        '      <physvol name="pv_mb_portal_gas"><volumeref ref="vol_mb_portal_gas"/>',
        f'        <position unit="m" x="0" y="{gas_center:.9f}" z="0"/>{upright}',
        '      </physvol>',
        '    </volume>',
        *leg_volumes,
        '    <volume name="vol_mb_hall_air"><materialref ref="MB_AIR"/><solidref ref="mb_hall_air"/>',
        *leg_placements,
        *part_placements["hall_air"],
        '      <physvol name="pv_mb_tank"><volumeref ref="vol_mb_tank"/><rotation unit="deg" x="-90" y="0" z="0"/></physvol>',
        '    </volume>',
        '    <volume name="vol_mb_enclosure"><materialref ref="MB_CONCRETE"/><solidref ref="mb_enclosure"/>',
        '      <physvol name="pv_mb_hall_air"><volumeref ref="vol_mb_hall_air"/></physvol>',
        '    </volume>',
        '    <volume name="vol_mb_overburden"><materialref ref="MB_DIRT"/><solidref ref="mb_overburden"/></volume>',
        '    <volume name="vol_mb_ground"><materialref ref="MB_DIRT"/><solidref ref="mb_ground"/></volume>',
        '    <volume name="vol_mb_corridor_air"><materialref ref="MB_AIR"/><solidref ref="mb_corridor_air"/></volume>',
        '    <volume name="vol_mb_corridor"><materialref ref="MB_CONCRETE"/><solidref ref="mb_corridor"/>',
        f'      <physvol name="pv_mb_corridor_air"><volumeref ref="vol_mb_corridor_air"/>'
        f'<position unit="m" {xyz(corridor_air_center - corridor_center)}/></physvol>',
        '    </volume>',
        '    <volume name="vol_mb_pit_air"><materialref ref="MB_AIR"/><solidref ref="mb_pit_air"/></volume>',
        '    <volume name="vol_mb_utility_pit"><materialref ref="MB_CONCRETE"/><solidref ref="mb_utility_pit"/>',
        f'      <physvol name="pv_mb_pit_air"><volumeref ref="vol_mb_pit_air"/>'
        f'<position unit="m" {xyz(pit_air_center - pit_center)}/></physvol>',
        '    </volume>',
    ])

    # Phototubes and flasks have borosilicate glass. The filling of the flasks,
    # MB_LUDOX, is assumed to be water with 31% silica by weight.
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<gdml>
  <define/>
  <materials>
    <isotope N="1" Z="1" name="mb_H1"><atom unit="g/mole" value="1.008"/></isotope>
    <element name="mb_H"><fraction n="1.0" ref="mb_H1"/></element>
    <isotope N="11" Z="5" name="mb_B11"><atom unit="g/mole" value="10.81"/></isotope>
    <element name="mb_B"><fraction n="1.0" ref="mb_B11"/></element>
    <isotope N="12" Z="6" name="mb_C12"><atom unit="g/mole" value="12.0"/></isotope>
    <element name="mb_C"><fraction n="1.0" ref="mb_C12"/></element>
    <isotope N="14" Z="7" name="mb_N14"><atom unit="g/mole" value="14.0"/></isotope>
    <element name="mb_N"><fraction n="1.0" ref="mb_N14"/></element>
    <isotope N="16" Z="8" name="mb_O16"><atom unit="g/mole" value="16.0"/></isotope>
    <element name="mb_O"><fraction n="1.0" ref="mb_O16"/></element>
    <isotope N="23" Z="11" name="mb_Na23"><atom unit="g/mole" value="22.99"/></isotope>
    <element name="mb_Na"><fraction n="1.0" ref="mb_Na23"/></element>
    <isotope N="24" Z="12" name="mb_Mg24"><atom unit="g/mole" value="24.0"/></isotope>
    <element name="mb_Mg"><fraction n="1.0" ref="mb_Mg24"/></element>
    <isotope N="27" Z="13" name="mb_Al27"><atom unit="g/mole" value="26.98"/></isotope>
    <element name="mb_Al"><fraction n="1.0" ref="mb_Al27"/></element>
    <isotope N="28" Z="14" name="mb_Si28"><atom unit="g/mole" value="28.09"/></isotope>
    <element name="mb_Si"><fraction n="1.0" ref="mb_Si28"/></element>
    <isotope N="39" Z="19" name="mb_K39"><atom unit="g/mole" value="39.098"/></isotope>
    <element name="mb_K"><fraction n="1.0" ref="mb_K39"/></element>
    <isotope N="40" Z="20" name="mb_Ca40"><atom unit="g/mole" value="40.08"/></isotope>
    <element name="mb_Ca"><fraction n="1.0" ref="mb_Ca40"/></element>
    <isotope N="52" Z="24" name="mb_Cr52"><atom unit="g/mole" value="51.996"/></isotope>
    <element name="mb_Cr"><fraction n="1.0" ref="mb_Cr52"/></element>
    <isotope N="55" Z="25" name="mb_Mn55"><atom unit="g/mole" value="54.938"/></isotope>
    <element name="mb_Mn"><fraction n="1.0" ref="mb_Mn55"/></element>
    <isotope N="56" Z="26" name="mb_Fe56"><atom unit="g/mole" value="55.845"/></isotope>
    <element name="mb_Fe"><fraction n="1.0" ref="mb_Fe56"/></element>
    <material name="MINERAL_OIL" state="liquid">
      <D unit="g/cm3" value="{OIL_DENSITY}"/>
      <fraction n="0.1437" ref="mb_H"/>
      <fraction n="0.8563" ref="mb_C"/>
    </material>
    <material name="MB_CARBON_STEEL" state="solid">
      <D unit="g/cm3" value="7.85"/>
      <fraction n="0.9874" ref="mb_Fe"/>
      <fraction n="0.0100" ref="mb_Mn"/>
      <fraction n="0.0026" ref="mb_C"/>
    </material>
    <material name="MB_ALUMINIUM" state="solid">
      <D unit="g/cm3" value="2.68"/>
      <fraction n="0.9725" ref="mb_Al"/>
      <fraction n="0.0250" ref="mb_Mg"/>
      <fraction n="0.0025" ref="mb_Cr"/>
    </material>
    <material name="MB_AIR" state="gas">
      <D unit="g/cm3" value="0.001225"/>
      <fraction n="0.7562" ref="mb_N"/>
      <fraction n="0.2438" ref="mb_O"/>
    </material>
    <material name="MB_NITROGEN" state="gas">
      <D unit="g/cm3" value="0.001165"/>
      <fraction n="1.0" ref="mb_N"/>
    </material>
    <material name="MB_CONCRETE" state="solid">
      <D unit="g/cm3" value="2.40"/>
      <fraction n="0.52" ref="mb_O"/>
      <fraction n="0.325" ref="mb_Si"/>
      <fraction n="0.06" ref="mb_Ca"/>
      <fraction n="0.015" ref="mb_Na"/>
      <fraction n="0.04" ref="mb_Fe"/>
      <fraction n="0.04" ref="mb_Al"/>
    </material>
    <material name="MB_GLASS" state="solid">
      <D unit="g/cm3" value="2.23"/>
      <fraction n="0.5396" ref="mb_O"/>
      <fraction n="0.3772" ref="mb_Si"/>
      <fraction n="0.0401" ref="mb_B"/>
      <fraction n="0.0282" ref="mb_Na"/>
      <fraction n="0.0116" ref="mb_Al"/>
      <fraction n="0.0033" ref="mb_K"/>
    </material>
    <material name="MB_VACUUM" state="gas">
      <D unit="g/cm3" value="1e-20"/>
      <fraction n="1.0" ref="mb_H"/>
    </material>
    <material name="MB_EPOXY" state="solid">
      <D unit="g/cm3" value="1.15"/>
      <fraction n="0.760" ref="mb_C"/>
      <fraction n="0.169" ref="mb_O"/>
      <fraction n="0.071" ref="mb_H"/>
    </material>
    <material name="MB_SCINTILLATOR" state="solid">
      <D unit="g/cm3" value="1.032"/>
      <fraction n="0.9152" ref="mb_C"/>
      <fraction n="0.0848" ref="mb_H"/>
    </material>
    <material name="MB_QUARTZ" state="solid">
      <D unit="g/cm3" value="2.20"/>
      <fraction n="0.5326" ref="mb_O"/>
      <fraction n="0.4674" ref="mb_Si"/>
    </material>
    <material name="MB_LUDOX" state="liquid">
      <D unit="g/cm3" value="1.20"/>
      <fraction n="0.7790" ref="mb_O"/>
      <fraction n="0.1435" ref="mb_Si"/>
      <fraction n="0.0775" ref="mb_H"/>
    </material>
    <material name="MB_DIRT" state="solid">
      <D unit="g/cm3" value="2.15"/>
      <fraction n="0.5717" ref="mb_O"/>
      <fraction n="0.2075" ref="mb_Si"/>
      <fraction n="0.0700" ref="mb_Ca"/>
      <fraction n="0.0512" ref="mb_C"/>
      <fraction n="0.0379" ref="mb_Mg"/>
      <fraction n="0.0244" ref="mb_Al"/>
      <fraction n="0.0147" ref="mb_H"/>
      <fraction n="0.0111" ref="mb_Fe"/>
      <fraction n="0.0081" ref="mb_K"/>
      <fraction n="0.0034" ref="mb_Na"/>
    </material>
  </materials>
  <solids>
{solids}
  </solids>
  <structure>
{volumes}
    <assembly name="mb_building">
      <physvol name="pv_mb_overburden"><volumeref ref="vol_mb_overburden"/>{upright}</physvol>
      <physvol name="pv_mb_enclosure"><volumeref ref="vol_mb_enclosure"/>{upright}</physvol>
{entrance_placements}
    </assembly>
    <volume name="vol_mb_world">
      <materialref ref="MB_AIR"/>
      <solidref ref="mb_world"/>
      <physvol name="pv_mb_ground"><volumeref ref="vol_mb_ground"/>{upright}</physvol>
      <physvol name="pv_mb_building"><volumeref ref="mb_building"/></physvol>
    </volume>
  </structure>
  <setup name="Default" version="1.0">
    <world ref="vol_mb_world"/>
  </setup>
</gdml>
"""


with open(OUTPUT, "w", encoding="utf-8") as gdml_file:
    gdml_file.write(build_gdml())
