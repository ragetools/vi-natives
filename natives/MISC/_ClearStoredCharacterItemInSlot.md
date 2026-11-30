---
ns: MISC
aliases: ["_CLEAR_SLOT_OF_PERSCHAR"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_STORED_CHARACTER_ITEM_IN_SLOT

```c
// 0x43B461B03BE025BF
void _CLEAR_STORED_CHARACTER_ITEM_IN_SLOT(Hash character, int slot);
```

## Parameters
* **character**:
* **slot**:

## Research
```json
{
 "rva": "0x03E83310",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "binary-searches perschar table 0x1478aba10 for the hash and resets slot (<23) records; script: if _GET_STORED_CHARACTER_ITEM_IN_SLOT(c,s)!=item then this(c,s) then 0x0FE70805F79483CA(c,item,s); loops clear slots 0..10",
 "estimate": "PERSCHAR::_CLEAR_SLOT_OF_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, slot 0..22): thunk 0x1427cbfe0 binary-searches the 0x948-byte records of persistent-character table 0x1478aba10 (count 0x1478aba18) and clears slot 'slot'; scripts loop slots 0..9 and 1..10 and call 0x0FE70805F79483CA(p0, p2, p1) after it; sorts after CLEAR_ROOM_FOR_ENTITY and 06F0"
}
```
