---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT

```c
// 0x3B9D8736CB06CE45
void _TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT(BOOL p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A580",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446b0e0: current thread (144f61e80); true -> 142e01050 adds it to the ped's component (141680e70) or, ped null, to set DAT_14ab76ce0 (robbery manager globals); false -> 141a0af40 removes it; scripts toggle it with a 0x200000 flag"
}
```
