---
ns: DATABINDING
confidence: rage.tools exe-behaviour-medium
---
## _DATABINDING_UNREGISTER_OBJECT

```c
// 0x74EC2C525D399F5C
void _DATABINDING_UNREGISTER_OBJECT(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE460",
 "calls": 167,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(object*) -> FUN_141a1b1c0 walks the binding map DAT_149e24950, matches the object and removes its entry (FUN_1444ce8a0); the inverse of 0xA6F1, called on teardown; handler sits before _DATABINDING_WRITE_DATA_BOOL"
}
```
