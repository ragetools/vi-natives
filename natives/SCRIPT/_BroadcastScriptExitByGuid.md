---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _BROADCAST_SCRIPT_EXIT_BY_GUID

```c
// 0x2BAF357063FBEB02
void _BROADCAST_SCRIPT_EXIT_BY_GUID(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F3B0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_BROADCAST_SCRIPT_EXIT_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid): 145258940 keys it in the per-thread script map DAT_14a922d08/d10 (records whose +0x44/+0x54 other natives set); sets record +0x51 = 1 if found, else 142b2fed0(key); gamemodes calls it on built guids; between BRING_VEHICLE_TO_HALT and 0x1DAF; meaning of +0x51 guessed"
}
```
