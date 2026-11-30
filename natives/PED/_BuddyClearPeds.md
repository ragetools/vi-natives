---
ns: PED
aliases: ["_CALM_PED_TOWARDS_ALL_PEDS"]
confidence: rage.tools exe-ghidra-consensus
---
## _BUDDY_CLEAR_PEDS

```c
// 0x00D2F92BE706DCA6
void _BUDDY_CLEAR_PEDS(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7040",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "resets every slot of the 8-handle list +0x6A4 (count +0x6C4) of the same ped component to 0x1FFFF; the list 0xCB36 adds to and 0x8453 removes from | blind second reading: _BUDDY_CLEAR_PEDS"
}
```
