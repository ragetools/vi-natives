---
ns: TASK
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
 "estimate": "TASK::_GET_HANDLE_FROM_SCENARIO_ENTITY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the int up in hash map 14a4a14a8/b0; the record's +4 is a handle in an entity pool, returned as an entity. Scripts pass it 0x48F99BB6(scenarioPoint) after DOES_SCENARIO_POINT_EXIST and read model dimensions and coords."
}
```
