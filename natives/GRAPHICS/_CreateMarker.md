---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_MARKER

```c
// 0x3EE3A8EDB00C611A
int _CREATE_MARKER(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C06A90",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(boxed struct: type hash, position, colour hash \"color_objective\", rotation, scale vector, alpha) -> 143c35a80 -> script handler (thread+0x378) vfunc +0x98 creates a resource and returns its id. Freed by 0xAD5DE3C4D6CD6A2C in REMOVE_ENTITY_TAG..REMOVE_MODEL_HIDE (script resource 0x55), so REMOVE_MARKER/CREATE_MARKER fit both brackets; CHECKPOINT does not"
}
```
