---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_ROBBERY_PED_RESPONSE

```c
// 0xD5E67457C2683A11
void _SET_ROBBERY_PED_RESPONSE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A3B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ROBBERY_PED_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, byte); 14446b2d0: ped ECS component 140d01e10, 142dc3ad0 stores the byte at +0x5ec0; one call, player ped with 4, among player setup natives; its helper sits with the robbery helpers 14446b3b0/b430; must sort between 0xABADDE9E489FCD2A and _SET_ROBBERY_SAFE_STATE"
}
```
