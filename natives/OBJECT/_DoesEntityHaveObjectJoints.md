---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _DOES_ENTITY_HAVE_OBJECT_JOINTS

```c
// 0xE46A622DC81984BA
BOOL _DOES_ENTITY_HAVE_OBJECT_JOINTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FE460",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves entity, requires type mask 0x1c, inspects its fragment data; shares engine code with _LATCH_OBJECT_JOINT/_UNLATCH_OBJECT_JOINT; the call site (joint script) then loops joints 0..7 after FIX_OBJECT_FRAGMENT. | third blind reading agrees: _DOES_ENTITY_HAVE_OBJECT_JOINTS"
}
```
