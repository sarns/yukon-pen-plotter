; Test drawing: 100 mm square with both diagonals
; Pen: Z5 = up, Z0 = down (servo)
; Before: $H or button B (homing), load A3 paper landscape, insert pen.
; Square from X165/Y120 to X265/Y220 (middle of the travel range).
G21
G90
G0 Z5
G4 P0.3
G0 X165 Y120 F6000
G1 Z0 F3000
G4 P0.3
G1 X265 Y120 F3000
G1 X265 Y220
G1 X165 Y220
G1 X165 Y120
G0 Z5
G4 P0.3
; Diagonal 1: bottom left to top right
G0 X165 Y120 F6000
G1 Z0 F3000
G4 P0.3
G1 X265 Y220 F3000
G0 Z5
G4 P0.3
; Diagonal 2: bottom right to top left
G0 X265 Y120 F6000
G1 Z0 F3000
G4 P0.3
G1 X165 Y220 F3000
G0 Z5
G4 P0.3
G0 X10 Y10 F6000
M2
