---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SUB_VOLUME_SET_ENABLED

```c
// 0x37B74C570D5DE885
void _SUB_VOLUME_SET_ENABLED(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044651F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_SUB_VOLUME_SET_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume, bool, bool) -> 14447b570: finds the volume id in table DAT_14a9e88c0 (count +0x1c, 0x20-byte entries from +0x20, key +0x10), releases the entry object (1406bce60) and removes it when disabling; scripts pass _TAG_GET_VOLUME(x), 0/1, 1; placeholder word forced by the bracket"
}
```
