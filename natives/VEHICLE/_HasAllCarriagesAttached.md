---
ns: VEHICLE
aliases: ["_HAS_DERAILED"]
confidence: rage.tools estimate low
---
## _HAS_ALL_CARRIAGES_ATTACHED

```c
// 0x3090BE32D0316550
BOOL _HAS_ALL_CARRIAGES_ATTACHED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87FA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_HAS_ALL_CARRIAGES_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "CVehicle type +0x30==2 and +0xfa in 12..14 (train), train component 140830a60 byte +0xd8 bit 2; story000 skips vehicle states 2/3 when true; meaning of the bit is a guess"
}
```
