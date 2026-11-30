---
ns: PED
aliases: ["_IS_PED_STATUS_FLAG_SET"]
confidence: rage.tools estimate low
---
## _IS_PED_ALERTED

```c
// 0x1DBE99FD7A931702
BOOL _IS_PED_ALERTED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C100",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_ALERTED",
 "estimate_confidence": "low",
 "estimate_evidence": "calls the same 143ea0360 as 0x8AE0 (component 0x4c byte +0x18 bit 5); hangout tattoo script releases the partner ped (SET_PED_AS_NO_LONGER_NEEDED) when it turns true"
}
```
