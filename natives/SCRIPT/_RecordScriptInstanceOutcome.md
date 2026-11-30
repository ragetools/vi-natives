---
ns: SCRIPT
aliases: ["_RECORD_SCRIPT_HANDLE_VALUE"]
confidence: rage.tools estimate low
---
## _RECORD_SCRIPT_INSTANCE_OUTCOME

```c
// 0xB485741871C710D6
void _RECORD_SCRIPT_INSTANCE_OUTCOME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C9D0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_RECORD_SCRIPT_INSTANCE_OUTCOME",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves an instance handle in pool DAT_14a922ec8, gets its guid, then the same outcome logic as 0x0E08 (codes 12/13/14 bump counters); gamemodes calls it with 12/13 on events."
}
```
