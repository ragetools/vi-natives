---
ns: STREAMING
aliases: ["_SET_SUPPRESSED_FEATURE"]
confidence: rage.tools estimate low
---
## _SET_SWITCH_STREAMING_FLAGS

```c
// 0xC5445812B8BAA3E4
void _SET_SWITCH_STREAMING_FLAGS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462A30",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_SWITCH_STREAMING_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets or clears bit (index & 3) in global mask 0x147bd5a54 after a thread-state check; one mission calls (1,1) before and (1,0) after a vehicle sequence at fixed coords; words invented"
}
```
