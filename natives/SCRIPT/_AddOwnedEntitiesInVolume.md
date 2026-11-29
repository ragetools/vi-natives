---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _ADD_OWNED_ENTITIES_IN_VOLUME

```c
// 0x3E0305B7E716C140
int _ADD_OWNED_ENTITIES_IN_VOLUME(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C04B50",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_ADD_OWNED_ENTITIES_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume from _TAG_GET_VOLUME, bool, bool) -> int: 143c38790 builds script command type 0x35 (1429eaee0) and submits it to the current script handler (class 0x2a72c62b); F919 builds type 0x36 for an entity; sorts before ADD_OWNED_EXPLOSION; noun is a guess"
}
```
