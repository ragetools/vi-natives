---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _ROPE_ADD_ATTACHMENT

```c
// 0xF5DC24FD0C884394
BOOL _ROPE_ADD_ATTACHMENT(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044614B0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(rope, &desc, &out) -> bool: 14447f6b0 resolves the rope (CObject subtype +0xc0 == 0xe, component 0x13 +0x18); desc holds two point specs (type 1 vertex / 2 distance / 3 sub-spec) plus attach blocks at +0x24 and +0x80; 141596de0 adds the attachment, sets +0x2a2 bit 7 and writes {1, id, type} to out; kidnap script releases an end (0x3261) then calls it; rope from the worldropedefinitions/modelroped"
}
```
