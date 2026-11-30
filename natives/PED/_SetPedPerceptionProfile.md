---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_PERCEPTION_PROFILE

```c
// 0x6B61356A2F44E035
void _SET_PED_PERCEPTION_PROFILE(Ped p0, Hash profile);
```

## Parameters
* **p0**:
* **profile**:

## Research
```json
{
 "rva": "0x04BDA300",
 "calls": 98,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Targeting component +0x158 = hash (overrides model default +0x258); a table keyed by it supplies defaults for the four sub-profiles +0x15c..+0x168 before rebuilding (FUN_14136b860, shared with _SET_PED_DRUNKNESS). Set on combat peds beside combat attributes. | blind second reading: _SET_PED_PERCEPTION_PROFILE"
}
```
