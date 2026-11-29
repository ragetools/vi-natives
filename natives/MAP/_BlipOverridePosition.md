---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _BLIP_OVERRIDE_POSITION

```c
// 0x054A6C54798FC8A8
BOOL _BLIP_OVERRIDE_POSITION(int p0, BOOL p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BC4E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(blip, bool enable, Vector3) -> bool; 1444f89d0 -> 1429e9bf0 copies a 16-byte vector into override +0x80 or clears its byte; wrapper func_019C69(blip, coords) / func_019C7D(blip) with a zero vector; sorts before BLIP_REMOVE_MODIFIER"
}
```
