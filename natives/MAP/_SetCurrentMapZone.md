---
ns: MAP
aliases: ["_SET_MINIMAP_ZONE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_CURRENT_MAP_ZONE

```c
// 0x439336FF59A81362
void _SET_CURRENT_MAP_ZONE(Hash zone);
```

## Parameters
* **zone**:

## Research
```json
{
 "rva": "0x044C2C00",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "If the minimap manager's zone (read via the _RESET_MINIMAP_CURRENT_ZONE helper) differs, writes it and refreshes the waypoint data; scripts pass Hash(\"void\") / Hash(\"world\"); modpapi calls it _SET_MINIMAP_ZONE, which sorts outside the window",
 "estimate": "MAP::_SET_CURRENT_MAP_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: FUN_1444ef0a0(int): if the value of manager FUN_14178a960 (read FUN_140b83fc0) differs, writes it (FUN_141b16200) and refreshes the waypoint manager (FUN_1422e0100 on 0x140d8a760); old guess _SET_MINIMAP_ZONE is out of order after _SET_BLIP_TYPE_ENABLED"
}
```
