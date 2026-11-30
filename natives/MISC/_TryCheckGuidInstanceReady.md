---
ns: MISC
aliases: ["_TRY_CHECK_INSTANCE_CONTENT_READY"]
confidence: rage.tools estimate low
---
## _TRY_CHECK_GUID_INSTANCE_READY

```c
// 0x14DE7FE35905C6C5
BOOL _TRY_CHECK_GUID_INSTANCE_READY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96690",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_CHECK_GUID_INSTANCE_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "Keys the guid (145258940), finds the instance record in DAT_14a922d08/d10 and returns 142b2d320(record, bool) > 4 (content state ready); called right after the instance-coords update native."
}
```
