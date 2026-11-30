---
ns: SCRIPT
aliases: ["_SET_SCRIPT_SIGNAL"]
confidence: rage.tools exe-ghidra-medium
---
## _POST_SCRIPT_SIGNAL

```c
// 0x1E5CB67576A79F57
void _POST_SCRIPT_SIGNAL(Hash p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x029CC510",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "1429ccdf0 inserts an entry for the hash into the signal map with a 2-cell payload (scripts pass default(Cells2) or a struct); read by 0x53DA/0x1485, consumed by 0x3669/0x967A; SET would sort after the later _SERIALIZE_SCRIPT_OBJECT"
}
```
