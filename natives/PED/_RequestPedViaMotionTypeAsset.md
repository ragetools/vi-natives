---
ns: PED
aliases: ["_REQUEST_MOTION_TYPE_ASSET", "REQUEST_MOTION_TYPE_ASSET"]
confidence: rage.tools exe-ghidra-consensus
---
## _REQUEST_PED_VIA_MOTION_TYPE_ASSET

```c
// 0x656E61FC0815DAF4
void _REQUEST_PED_VIA_MOTION_TYPE_ASSET(Hash motionType, Ped p1);
```

## Parameters
* **motionType**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4920",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(hash, ped): builds a type-0x25 request (1429ea840, shared only with _REQUEST_PED_EMOTIONAL_PRESET) and posts it via vfunc +0x98; scripts pass motion types like injured_prone; decompiler calls it _REQUEST_MOTION_TYPE_ASSET but the window forces REQUEST_PED_VE..VI, noun forced | blind second reading: _REQUEST_PED_VELOCITY_MOTION_TYPE_ASSET"
}
```
