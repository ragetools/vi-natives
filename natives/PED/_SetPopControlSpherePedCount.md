---
ns: PED
confidence: rage.tools estimate low
---
## _SET_POP_CONTROL_SPHERE_PED_COUNT

```c
// 0xB9C4B7B3F8775C43
void _SET_POP_CONTROL_SPHERE_PED_COUNT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDB270",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SET_POP_CONTROL_SPHERE_PED_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): FUN_144bdf830 stores DAT_14a9e8ac8; FUN_1413001c0 uses it as a loop count and zeroes it (with DAT_14a9e8acc, see 0xE651) when the pop control sphere is cleared; scripts pass 2 right before _SET_POP_CONTROL_SPHERE and 0 before its clear 0x02A77F5F1904E205; bracket 0x30C5 < x < 0x047A (_SET_PROFILE_HASH_FOR_PED low)"
}
```
