---
ns: PED
aliases: ["_CANCEL_PED_ACTIONS"]
confidence: rage.tools estimate low
---
## _CLEANUP_ACTIVITY_PED_STATE

```c
// 0xEFD6DB54B79843AA
void _CLEANUP_ACTIVITY_PED_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F7B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEANUP_ACTIVITY_PED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped, takes component via 35-user getter, resets handle sets at +0x1470/+0x14c0, state +0xd90, frees the +0x1518 object (size 0x340); script calls it on PLAYER_PED_ID before re-arming with 0x4A65139BDC9381C0."
}
```
