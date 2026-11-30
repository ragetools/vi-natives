---
ns: BUILTIN
aliases: ["_CAM_CREATE_DATA_BINDING"]
confidence: rage.tools estimate low
---
## _BUILD_TYPED_ARRAY_FROM_DATA

```c
// 0xE217F6D11336F48E
Any _BUILD_TYPED_ARRAY_FROM_DATA(Any p0, Any p1, Entity p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CCDAA0",
 "calls": 12,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "BUILTIN::_BUILD_TYPED_ARRAY_FROM_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceac90 takes an element count (1444b56d0), looks up the type info (143cdba00), allocates an array of that many elements (140aeb590) and copies each from the source data (140e5eee0); returns the new handle. headerdata.cs passes typeof(...) as the type."
}
```
