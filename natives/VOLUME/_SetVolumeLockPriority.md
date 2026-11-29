---
ns: VOLUME
confidence: rage.tools estimate low
---
## _SET_VOLUME_LOCK_PRIORITY

```c
// 0xD9EA41BA8BC5573A
void _SET_VOLUME_LOCK_PRIORITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95130",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VOLUME::_SET_VOLUME_LOCK_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int) -> 141333cb0 -> 14266cb70(manager 14a4bbff8, second, first); one call (gamemodes) beside _RELEASE_LOCK_VOLUME; the 14266xxxx module also serves 0xAA15; bracket SET_VOLUME_COORDS..0xAA15"
}
```
