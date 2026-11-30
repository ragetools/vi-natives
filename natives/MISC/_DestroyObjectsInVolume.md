---
ns: MISC
confidence: rage.tools estimate low
---
## _DESTROY_OBJECTS_IN_VOLUME

```c
// 0x7E91805A03AEDDFF
void _DESTROY_OBJECTS_IN_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83B50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_DESTROY_OBJECTS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "gets the volume (0x1415a98f0, type check 0x2a72c62b), its bounds via vfunc +0x60, and runs entity iterator 0x140637630 with callback 0x143eb6410 over type-4 objects; scripts call it after _CLEAR_VOLUME_AREA_WITH_FLAGS(vol,1024)"
}
```
