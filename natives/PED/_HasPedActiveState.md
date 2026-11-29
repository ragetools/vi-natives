---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_PED_ACTIVE_STATE

```c
// 0xB178F8B7600A064D
BOOL _HAS_PED_ACTIVE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFA80",
 "calls": 561,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_PED_ACTIVE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14192b1a0(ped +0x9C id): record of id class 0x60000 (FUN_144ef6280, pool DAT_14abbeee8) +0x128 != 1; the engine's other caller FUN_141c97b40 (a ped kill/reset path) runs FUN_141ec84f0 when it is true; order conflict: if _HAS_REQUESTED_CARRIABLE_CONFIG_LOADED at 0x44bf900 is right, a HAS_PED_ name cannot sit here"
}
```
