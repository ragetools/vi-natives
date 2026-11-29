---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LOG_EVENT_START

```c
// 0xB072DED4B6622B03
void _LOG_EVENT_START(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C144D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* -> 141ac9560 -> 141ac95d0 builds the metric of vtable 0x146203b30, name decoded 'EVENT_START' (xor i-0x3e); posted like 0xB69F; sorts after CAMERA_ACTION"
}
```
