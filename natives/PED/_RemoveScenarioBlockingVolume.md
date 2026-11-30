---
ns: PED
aliases: ["REMOVE_SCENARIO_BLOCKING_VOLUME"]
confidence: rage.tools estimate low
---
## _REMOVE_SCENARIO_BLOCKING_VOLUME

```c
// 0x25568505BB137518
void _REMOVE_SCENARIO_BLOCKING_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460F60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_SCENARIO_BLOCKING_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the id up in table 147bdb960 and removes it through 142223670, shared with REMOVE_SCENARIO_BLOCKING_AREAS; one shared.cs call; noun guessed"
}
```
