---
ns: MISC
aliases: ["TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM"]
confidence: rage.tools estimate low
---
## _TRY_BEGIN_GUID_INSTANCE_REQUEST

```c
// 0x03029916C19AE4B1
int _TRY_BEGIN_GUID_INSTANCE_REQUEST(Entity p0, Any* p1, Any p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A965A0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_TRY_BEGIN_GUID_INSTANCE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "Guid (2 cells) keyed into instance map DAT_14a922d08 via 141b9ba00, returns a state code and writes a pool handle when state >= 5; gamemodes tests the result == 3. Sorts between _TRY_ACQUIRE_* and _TRY_CHECK_*."
}
```
