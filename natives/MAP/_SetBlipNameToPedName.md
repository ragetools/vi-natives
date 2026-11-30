---
ns: MAP
aliases: ["SET_BLIP_NAME_TO_PED_NAME"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_BLIP_NAME_TO_PED_NAME

```c
// 0x2DC925CBECF754D5
void _SET_BLIP_NAME_TO_PED_NAME(Blip blip, Entity p1);
```

## Parameters
* **blip**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2920",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the blip, builds a name label with the helper SET_BLIP_NAME_TO_PLAYER_NAME uses and applies it with the _BLIP_SET_TEXT helper; shared.cs passes (blip, stored entity); sorts just before SET_BLIP_NAME_TO_PLAYER_NAME",
 "estimate": "MAP::SET_BLIP_NAME_TO_PED_NAME",
 "estimate_confidence": "low"
}
```
