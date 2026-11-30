---
ns: SCRIPT
aliases: ["_GET_ENTITY_STATE_IN_MAP_DATA"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_FIXTURE_ROBBERY_INFO

```c
// 0xE4F7CE1717B715B2
BOOL _GET_FIXTURE_ROBBERY_INFO(Hash site, int index, Any* outInfo);
```

## Parameters
* **site**:
* **index**:
* **outInfo**:

## Return value

## Research
```json
{
 "rva": "0x04468F90",
 "calls": 105,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14190fd20: site in DAT_14ab76980, struct type hash picks the fixture kind (1,4,7,8,11,14), fills the info from that fixture; scripts pass RobberyTillInfo/RobberySafeInfo and sum f_8/f_10; getter of _SET_FIXTURE_ROBBERY_INFO (shared callees)",
 "estimate": "ENTITY::_GET_ENTITY_STATE_IN_MAP_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14190fd20(hash, index, struct*) over the hash-keyed container table DAT_14ab76980, filled from the live entity, written back by 0x2E10519A07E5E22B (unnamed, in the STREAMING run at 0x446a160); sorts before GET_ID_OF_THIS_THREAD; the noun map data is still a guess"
}
```
