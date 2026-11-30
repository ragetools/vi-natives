---
ns: PED
confidence: rage.tools listing-guess
---
## _ADD_SCENARIO_BLOCKING_VOLUME

```c
// 0x1A24ECD6B3C636A5
int _ADD_SCENARIO_BLOCKING_VOLUME(Volume p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445CA30",
 "calls": 140,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CLEAR_GENERATION_OF_SCENARIOS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the volume, creates a script-owned scenario blocking resource (type 0x2a) with flags & 0x3ff and returns its id, -1 if no volume; used with _CLEAR_VOLUME_AREA; the guide's ADD_* sorts outside CLEAR_FOCUS..CLEAR_HD_AREA, so a CLEAR_G* name, noun guessed"
}
```
