---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_PROP_DATA

```c
// 0xD8EC7AB144E0E2FC
BOOL _TAG_GET_PROP_DATA(unsigned int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467670",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, &out) -> 144472e40 -> 1429fedc0 (scope list +0x130/+0x138, the prop list) copies a 48-byte record, returns found; same shape as shipped _TAG_GET_VEHICLE_DATA and lies just before shipped _TAG_GET_PROP, as PED_DATA lies before PED"
}
```
