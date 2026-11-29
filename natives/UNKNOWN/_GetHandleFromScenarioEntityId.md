---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_HANDLE_FROM_SCENARIO_ENTITY_ID

```c
// 0x73F8039A431D57CB
Entity _GET_HANDLE_FROM_SCENARIO_ENTITY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A832A0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "UNKNOWN::_GET_HANDLE_FROM_SCENARIO_ENTITY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int id -> entity: hash map DAT_14a4a14a8/b0 by the int (14080e0b0), record +4 is a handle in pool DAT_14abbe8c8 (144f8cb60), returned as an entity handle; scripts feed it 0x48F99BB6E9DD9D4D(scenario point) and test DOES_ENTITY_EXIST; must sort after 0x516CCA3A3FB37DC3 (rod component too) and before _GET_HAS_PED_GOT_WEAPON"
}
```
