---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _ADD_LISTENER_TO_PED_BLACKBOARD_KEY

```c
// 0xD0524070845C8EA8
int _ADD_LISTENER_TO_PED_BLACKBOARD_KEY(Ped p0, Hash key, Any* callback);
```

## Parameters
* **p0**:
* **key**:
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x04BC61A0",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "ped blackboard component (+0x40, as the _GET_PED_BLACKBOARD_* natives) -> FUN_1431daaf0 registers the script delegate on the key and returns a listener handle; scripts pass player ped, 0xCC31EF4A and a function",
 "estimate": "PED::_ADD_LISTENER_TO_PED_BLACKBOARD_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, key hash, System.Delegate) -> handle: FUN_144bef9a0 on the ped blackboard component FUN_144e6ea40/FUN_144e6e9f0 (same as 0x6816C417B7191100, which reads a key), FUN_1431daaf0(bb, hash, delegate, &out, 0x1a, 0xff) returns the listener handle; keys include 0x5D4EADF6 \"IsSwimming\"; sorts after 0xFCF5 and before _ADD_NAVMESH_BLOCKING_AREA; words guessed"
}
```
