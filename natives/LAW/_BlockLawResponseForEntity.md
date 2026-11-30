---
ns: LAW
aliases: ["_BLOCK_LAW_RESPONSE_FOR_PED"]
confidence: rage.tools estimate low
---
## _BLOCK_LAW_RESPONSE_FOR_ENTITY

```c
// 0x21066F23131802B8
int _BLOCK_LAW_RESPONSE_FOR_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E82CB0",
 "calls": 115,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_BLOCK_LAW_RESPONSE_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: writes 0 to the return and ignores args; scripts call it with (ped or vehicle, 1) beside _SET_PED_LAW_BEHAVIOUR and vehicle setup; only the LAW-heavy bracket before _BLOCK_PED_CRIME_TYPE constrains it"
}
```
