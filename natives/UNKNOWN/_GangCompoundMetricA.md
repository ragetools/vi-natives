---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GANG_COMPOUND_METRIC_A

```c
// 0xEA14A239DDF47B1B
void _GANG_COMPOUND_METRIC_A(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445D960",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_GANG_COMPOUND_METRIC_A",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash, compound hash): queues a command object from pool 0x148568a78 (ctor 14332e850, vtable 1463efb60) into the metrics queue [0x14a922f98] (141158ae0); every vfunc of the command is a stub in this build; shared.cs calls it after 95A9 on compound event 4 and in func_54680C; faction falls back to 0xB94FC338 \"criminal\"; words guessed, sorts FIND_SCENARIO_OF_TYPE_HASH..GET_CL"
}
```
