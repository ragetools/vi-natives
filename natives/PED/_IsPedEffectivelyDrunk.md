---
ns: PED
aliases: ["_IS_PED_DRUNK", "IS_PED_DRUNK"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_PED_EFFECTIVELY_DRUNK

```c
// 0x10E774DDAF0EDB19
BOOL _IS_PED_EFFECTIVELY_DRUNK(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD02E0",
 "calls": 44,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> component slot 0x2d channel 10 value > 0, the channel _SET_PED_DRUNKNESS writes; scripts pick drunk dialogue with it; the window (after IS_PED_DUCKING) rules out _IS_PED_DRUNK",
 "estimate": "PED::IS_PED_DRUNK",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: after IS_PED_DYING; ped -> FUN_142144e80: component (3<<17, slot 0x2d, FUN_1451585e0) channel 10 value > 0; channel 10 is the one _SET_PED_DRUNKNESS writes (FUN_145e8edb0 -> FUN_14143f130, EDX=0xa) and 0x11F9F41C1A1C8E20 clears; RDR2 name inside the packet bracket IS_PED_DOING_DRIVEBY..IS_PED_EVASIVE_DIVING, but it sorts before IS_PED_DUCKING (0x4bd0190, a stub returning 0) and _IS_PE"
}
```
