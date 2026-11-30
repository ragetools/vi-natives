---
ns: MISC
aliases: ["_MOVE_PERSCHAR_SLOT"]
confidence: rage.tools exe-ghidra-medium
---
## _MOVE_STORED_CHARACTER_ITEM

```c
// 0xD6D2DC0371BFC197
BOOL _MOVE_STORED_CHARACTER_ITEM(Hash character, int fromSlot, int toSlot);
```

## Parameters
* **character**:
* **fromSlot**:
* **toSlot**:

## Return value

## Research
```json
{
 "rva": "0x03E8E6B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Slots < 0x17, from != to: in the perschar record (DAT_1478aba10) moves the 0x58-byte slot from into an empty slot to and clears from. Script calls it after MISC._GET_STORED_CHARACTER_ITEM_IN_SLOT on the same character.",
 "estimate": "PERSCHAR::_MOVE_PERSCHAR_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, slot a, slot b), slots < 0x17 and a != b: swaps two 0x58-byte slots at +0x68 of the 0x948-byte perschar record (DAT_1478aba10); script passes the jason/lucia player hashes; sorts before NUM_CRIMES_SUPPRESSED"
}
```
