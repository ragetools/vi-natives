---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_INSTANCE_HAS_COMPONENT_OF_KIND

```c
// 0xAABEA727DE03C1ED
BOOL _GET_INSTANCE_HAS_COMPONENT_OF_KIND(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_INSTANCE_HAS_COMPONENT_OF_KIND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int handle in pool DAT_14a922ec8 (index>>8, generation byte; valid check 0x7C9005E835A5EA6D, made from a guid by 0x21B255C247FD2A6A) -> record guid +8 -> content map DAT_14a922c08 entry +0x18 -> 141fc5960(obj, 2) finds a child of class 0x1E674152/0x4FC99593/0xA3F831D8 -> bool; noun INSTANCE is a guess; must sort below _GET_INTERIOR_DIRT_LEVEL"
}
```
