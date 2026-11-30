---
ns: STREAMING
aliases: ["START_PLAYER_SWITCH"]
confidence: rage.tools exe-ghidra-medium
---
## _START_PLAYER_SWITCH

```c
// 0x418326E5C44A0CB2
void _START_PLAYER_SWITCH(Any* switchParams);
```

## Parameters
* **switchParams**:

## Research
```json
{
 "rva": "0x04462E90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Struct {from ped, to ped, flags +0x20, type +0x24}: both peds resolved, refused while a switch runs (1451ed070), sets switch state 5; the GTA V START_PLAYER_SWITCH(from,to,flags,type) packed in a struct; sorts before START_SHAPE_TEST_BOX",
 "estimate": "STREAMING::START_PLAYER_SWITCH",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (&{from ped, to ped, flags +0x20, type +0x24}): both peds resolved as CPed, refused while a switch runs (1451ed070), 14265bad0 sets switch state 0x1476d4a40 = 5; script sets flags OR 0x100000 and type 3 or a stored one: GTA V START_PLAYER_SWITCH(from, to, flags, switchType) packed in one struct (so cells do not match); only GTA V name in START_EXPENSIVE..START_SHAPE that fits; GET_"
}
```
