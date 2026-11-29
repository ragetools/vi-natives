---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_TYPE_FROM_ID

```c
// 0x030D885829952274
Any _GET_SCRIPT_TYPE_FROM_ID(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03DDF0F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(int64 id) -> handle: 0x143ddfc50 probes the current thread map +0x248/+0x250 keyed by the 64-bit id, else 0x140c275f0(thread +0x270, id) and caches it, then scans 0x14abc3cc0 (0x66 entries); scripts compare the result with System.Type.op_Equality/op_Inequality(x, 0), so it returns a System.Type; no bracket"
}
```
