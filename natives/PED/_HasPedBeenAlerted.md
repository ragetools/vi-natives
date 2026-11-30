---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_PED_BEEN_ALERTED

```c
// 0x57EBCFE1329660B8
BOOL _HAS_PED_BEEN_ALERTED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCEE60",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> component slot 0x25 (FUN_144fa1860) byte +0xe4d bit 4; scripts delete the ped quietly when false and continue the event when true (atmmugging, backseatholdup); noun guessed | blind second reading: _HAS_PED_BEEN_SEEN"
}
```
