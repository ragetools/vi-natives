---
ns: VOLUME
confidence: rage.tools estimate low
---
## _CLEAR_VOLUME_SCRIPT_OWNERSHIP

```c
// 0x45E4187C92A06196
void _CLEAR_VOLUME_SCRIPT_OWNERSHIP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FE00",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VOLUME::_CLEAR_VOLUME_SCRIPT_OWNERSHIP",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves a volume (getter shared with GET_VOLUME_COORDS etc.), finds the owning script handler (144e3bfa0/144e8f430), removes the volume from it (14266d5e0), and destroys the handler entry when it is empty."
}
```
