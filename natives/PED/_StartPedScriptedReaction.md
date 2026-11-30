---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _START_PED_SCRIPTED_REACTION

```c
// 0x0C193C41D7E53FD3
void _START_PED_SCRIPTED_REACTION(Ped p0, BOOL toggle, int durationMs);
```

## Parameters
* **p0**:
* **toggle**:
* **durationMs**:

## Research
```json
{
 "rva": "0x04A95800",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Gets/adds ped component (shared with SET_ANIMAL_MOOD) and starts it with the int (5000 or -1); when that succeeded and bool set, sets bit 2 of a ped component +0x4c. 0x16CF is its inverse. | blind second reading: _START_PED_SCRIPTED_MODE"
}
```
