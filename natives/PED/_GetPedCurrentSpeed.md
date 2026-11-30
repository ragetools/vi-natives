---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_CURRENT_SPEED

```c
// 0x239BA7AE13BF1BFB
float _GET_PED_CURRENT_SPEED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCC2D0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Reads float +0x144 of the ped component also used by GET_ENTITY_COORDS/HEADING; scripts test the player's value > 3.0 to widen an IS_PED_FACING_PED angle or before speech, consistent with a speed in m/s. | third blind reading agrees: _GET_PED_CURRENT_SPEED"
}
```
