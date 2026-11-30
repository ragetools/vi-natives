---
ns: MOBILE
aliases: ["_IS_PED_USING_TRANSPORT_SEAT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_PED_MOBILE_PHONE_ACTIVE

```c
// 0x7030AF245D52AA90
BOOL _IS_PED_MOBILE_PHONE_ACTIVE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18200",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Player-type ped: task 0x162 (144f3e9a0), then its child via 1405519b0 (shared with _GET_MOBILE_PHONE_STATE_FOR_PED) filtered to class 0xb0220d24; returns non-null. Emergent scripts bail out of actions when true, beside carrying checks. | adjudicated (B)"
}
```
