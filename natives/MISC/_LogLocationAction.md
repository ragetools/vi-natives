---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_LOCATION_ACTION

```c
// 0xBCCFDDF43BD542E9
void _LOG_LOCATION_ACTION(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14520",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* -> 141894ba0 -> 141894c20 builds the metric of vtable 0x146203f20, name decoded 'LOCATION_ACTION' (add 0xc0-i); posted like 0xB69F; sorts after EVENT_START"
}
```
