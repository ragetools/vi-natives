---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_TEMPORARY_SHOOT_RATE

```c
// 0x8667064CC3AD657D
void _SET_PED_TEMPORARY_SHOOT_RATE(Ped p0, int shootRate, int durationMs);
```

## Parameters
* **p0**:
* **shootRate**:
* **durationMs**:

## Research
```json
{
 "rva": "0x03CD87A0",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "combat component +0x10a0 object, 0x1427862c0(obj, value*0.01, ms) an expiring rate; scripts pass 50..900 with ms beside SET_PED_FIRING_PATTERN and accuracy profiles, like SET_PED_SHOOT_RATE's percentage. | blind second reading: _SET_PED_TEMPORARY_SHOOT_RATE"
}
```
