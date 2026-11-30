---
ns: HUD
aliases: ["_REMOVE_PED_FROM_LEGACY_SYSTEM"]
confidence: rage.tools estimate low
---
## _REMOVE_COP_BLIP_FROM_PED

```c
// 0x908FD97ABB8ECB62
void _REMOVE_COP_BLIP_FROM_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16290",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::_REMOVE_COP_BLIP_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: empty handler. Both callers run it on a ped just before DELETE_PED in the 0xE77C20FCE7C8AA9F() branch; official GTA V name in the window with the same 2-cell shape, unverifiable."
}
```
