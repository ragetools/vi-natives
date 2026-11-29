---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_OR_ADD_PICKUP

```c
// 0x10EBE15121CAB32A
BOOL _TAG_GET_OR_ADD_PICKUP(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466FC0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope) -> bool: 144474910 -> 1429fa070: MOV [RSP+0x20],0xBC9403C8 (joaat \"pickup\") then the generic worker 1429fa0f0 that _TAG_GET_OR_ADD_ITEM and prop use with their type; sorts PERSCHAR < PICKUP < shipped _TAG_GET_OR_ADD_PROP"
}
```
