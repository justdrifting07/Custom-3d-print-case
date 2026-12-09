# Rolled-ribbon case • proposed print and assembly plan

The approved exterior is number 1 with the 15° tray. This is a construction proposal for stationary desktop use. Dimensions introduced here are layout targets. The current appearance model still shows the earlier pedestal.

## Start with the hand opening

The old 62 mm pillar with two 10 mm walls leaves only **42 mm** between walls before wire bundles. Removing its three rear ties alone would give poor access and reduce torsional stiffness. Keep the load-bearing structure forward and broaden the cable bay behind it. Reserve a provisional **90 mm wide × 140 mm high clear rear approach** with rounded edges, measured between the installed PSU, shelf walls and dock. Mock it up in cardboard with your hand holding the largest connector and cables already clipped in place. The usable opening and the depth you can reach matter equally.

Keep the right-hand PSU boundary fixed because its existing clearance is about 6 mm. Flare the left cheek into the rear ends of the left shelves, shortening those ends locally. Keep the front shelf width. Stop the perforated shelf backs at the bay boundary. Keep the rear opening clear of bars, screw tips, connectors and cable loops. Put low-voltage cable clips on the inside cheeks and bring motherboard leads through radiused exits beside the dock. Give the external mains cord a separate retained route clear of the fan. Use the PSU's original inlet and enclosure.

## Load path and long-term PETG behavior

Use a short **closed structural section at the front of the pillar** with a shear web behind the front controls, plus two side cheeks extending back around the open bay. This puts a closed section where it can resist twisting while leaving the rear accessible. Keep a continuous ligament around the control cutout. Take the two M5 rods through the front section's side bosses from the base to the dock, separate from wires. Use broad metal spreaders and metal compression sleeves that bear end-to-end under the rod preload. Key the dock and pillar foot into wide seats to take shear and overturning loads. Confirm sleeve stack height lets both PETG seats engage without crushing them. Rods alone do not fix twisting.

| Design case | Desk-load hand estimate | Design response |
|---|---|---|
| Board, 3080 FE, tower cooler, tray and ribbon | Repo allowance of 8 kg gives 78 N. At 90 mm eccentricity that is 7.1 N·m. The 15° slope gives about 20 N downhill. | Both tray halves bear on a common dock with a positive downhill stop. Run deep underside ribs from the GPU bracket and board supports into the dock. Support the free end of the GPU at a rigid shroud point clear of its fans. Use the cooler's supplied backplate. |
| Each left shelf | Repo allowance of 3 kg at 40 mm gives 29 N and 1.18 N·m per shelf. | Seat each floor on two full-depth triangular root gussets spaced front to back. Use matching ledges on the pillar and broad bearing faces. The M4 bolts retain the shelf. |
| PSU and cradle | Provisional 4 kg combined allowance gives 39 N. At 100 mm from a single root this would be 3.9 N·m. | Support both edges. Add a narrow right-side upright from the base directly under the outer rail of the PSU shelf. Carry the inner rail on a pillar ledge. Align the outer foot with a reinforced base rib. Keep the fan intake open and support the PSU on its enclosure perimeter. |

These are design allowances, not measured equipment masses. Loads on the same side can add. Use the worst populated configuration with the opposite shelves empty when checking tipping. Weigh the assembled tray, loaded shelves and PSU/cradle before sizing final sections. Recalculate moments using their actual offsets. Resolve reactions at the four feet and check the combined center of mass stays inside their support polygon front-to-back and side-to-side, including any future GPU. The earlier closed-box stress and tilt figures cannot validate this redesign.

Prefer continuous perimeter walls, generous internal fillets, deep ribs and solid bearing zones around inserts and ledges. Keep perforations away from the web, root gussets and compression bosses. Keep loaded plastic out of cooler and PSU exhaust. The project's provisional loaded-PETG temperature target is below about 40 °C. A real temperature measurement at the loaded joint matters more than an infill percentage. Carry the assembled machine under the base; the ribbon is cosmetic.

## What to print separately

| Piece | Split, orientation and joint |
|---|---|
| Base | One 300 × 256 mm footprint, underside down, with ribs from the keyed pillar socket and right post to the feet. Recess the lower rod hardware clear of the desk. |
| Pillar, front controls, dock | One upright pillar printed on its hidden foot, about 272 mm tall. Separate removable front control insert with captive flange nuts and front-driven screws. Separate 15° dock with broad shoulders under both tray halves. Keep rod nut pockets accessible for loading before docking. |
| Four shelf floors, walls and PSU post | Two left floors, one right lower floor and one PSU floor. Separate perforated walls use slide-in lower tabs and outside-driven retaining screws. Print floors underside down. Seat the right post in the base, outside the open cable bay. Give fins, walls and gussets hidden mating tabs or sacrificial runners for plate contact. Separate supporting gussets can print on their hidden pillar-facing surface and key into both floor and pillar. |
| Tray | Two roughly 170 × 290 mm halves, ribbed underside down. Key the center seam under the board; two removable underside splice plates bridge it fore and aft of the dock. Both halves also bolt directly to the dock. Provide cooler-backplate access and preserve material around the gauge-confirmed standoffs. |
| Handle | Print each side silhouette as a single piece including its slim diagonal, rear upright and curved shoulder. Seat a keyed lower rail in the edge of each tray half. Use outward-accessible drive heads with screws into captive nuts, with heads clear of the board. A separate straight central grip joins the shoulders on concealed tongues with underside retainers. Locate the two joints on straight tangent sections. Print sides on hidden mating lands or removable inner runners, and the grip on sacrificial end lands, to protect the silver show faces. Verify the grip's remaining section around each joint before selecting screws. |
| GPU support and small retainers | Separate rear bracket mount, adjustable outboard GPU support, cable clips and PSU restraint. Use the PSU manufacturer's specified mounting screws and insertion depth. Provide hidden pockets for the deferred side GPU without putting hardware into the hand opening. |

Use the H2C single-nozzle envelope in printing.md with a real brim. The proposed tray halves, 300 mm base and 272 mm pillar are plausible on the recorded bed; confirm every oriented part, including runners, in Bambu Studio. Orient gussets so continuous extrusion paths follow the shelf load into the ledge. Check show surfaces in the slicer before committing a large part.

## Assembly and driver access

**First print group — standalone bench tray.** Plan a one-piece deck with four outboard feet and a tray attachment point for the directly slotted RTX 3080 FE’s factory rear I/O bracket. Build the permanent docking features into this first tray. Keep the cosmetic handle optional and give its roots outward-accessible retainers so it can be fitted after the board. Preload all captive nuts that electronics will later cover.

1. Confirm the one-piece deck fits the selected nozzle footprint with its brim. Use the split deck and underside splice plates only if that layout does not fit. Seat four non-slip feet on reinforced underside lands, outside the future dock and shelf envelopes. Keep the tray level in desk mode. Feet must clear every underside screw, rib and backplate, including under deflection. Space them around the loaded center of mass. Check rocking, seam deflection, and stability with representative dummy weights and cable pull before fitting electronics.
2. Install the gauge-confirmed standoffs, motherboard and cooler. Seat the RTX 3080 FE directly in the motherboard PCIe x16 slot and secure its factory I/O bracket to the tray before connecting cables. Keep the PSU in its own enclosure beside the tray on a stable surface with its intake clear. Provide slack and strain relief so its leads cannot tug the tray. A shelf-side GPU bracket and riser are optional future hardware. The pedestal, shelves and handle can all wait.

**Second print group — pedestal and docking.** Fit the control insert, ledges, shelves, PSU post and restraints to the empty pedestal. Preload captive hardware and tighten the M5 tie rods from underneath before transferring the electronics. Leave two short, straight tool paths on each side of the dock above the installed shelves and PSU.

3. Give the dock a broad 15° saddle keyed to both tray halves and a downhill shoulder. Add two underside lugs per tray half with captive M4 nuts. Matching dock ears accept four horizontal M4 retainers driven from the outer sides. The saddle supports the weight, the shoulder arrests sliding, and the retainers prevent lift-off. Position the lugs clear of the bench feet, splice plates and cable bay. Verify a straight driver can reach all four heads with the board, GPU, PSU and shelves installed. Size lugs, thread engagement and bolt lengths from the actual stack.
4. Shut down, disconnect power and external leads, and move the PSU to its shelf. Support the populated tray from its reinforced underside edges and lower it onto the keyed saddle. It must sit hands-free against its stop before the first screw goes in. Tighten the side retainers and reconnect through the rear cable bay. The board, GPU, cooler and bench feet stay attached; the reverse sequence returns the tray to the desk.

Before releasing the first tray, print a small mating sample of one saddle key, lug and dock ear. Check seating and driver clearance with the actual M4 hardware. Freeze the mating dimensions and hole locations in the shared tray/dock CAD parameters so the later pedestal fits the first print.

Use the tested clearance holes and nut pockets in fasteners.md. Select lengths from the actual clamped stack, washers and full nut height. Keep the recorded M5 recess enlargement as a fit-check item.

## Before full-size prints

Print a pillar/dock joint sample and one shelf-root sample in the intended PETG orientation. Use dummy weights and measure initial deflection at the tray edge and shelf tip, after 24 hours and after a week under representative operating temperatures. Inspect for increasing sag, layer cracks, rocking, loose hardware or pocket deformation. Recheck after unloading for permanent set. If deflection continues growing, increase bearing area, shorten the unsupported span or add a metal support before installing electronics. A week is a screening test; monitor again after the first month. Final joint sizes, shell stiffness, stability, driver clearances and long-term service life remain unverified.
