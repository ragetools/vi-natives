---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _REFRESH_SCRIPT_INSTANCE_TIMER

```c
// 0xC602C2023F669712
void _REFRESH_SCRIPT_INSTANCE_TIMER(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CAA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_REFRESH_SCRIPT_INSTANCE_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (instance handle, bool) -> 141338700: pool DAT_14a922ec8 record +0x28 = bool ? 0 : [0x14abbef40]; the same instance records as 0xBF68 and 0xFF31 in gamemodes.story000; sorts between REFILL_AMMO_IN_CURRENT_PED_WEAPON and 0x399E"
}
```
