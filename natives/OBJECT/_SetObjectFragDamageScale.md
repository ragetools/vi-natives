---
ns: OBJECT
aliases: ["SET_OBJECT_GLOW_IN_SAME_TEAM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_OBJECT_FRAG_DAMAGE_SCALE

```c
// 0x9CD391093154AB0B
void _SET_OBJECT_FRAG_DAMAGE_SCALE(Object p0, float scale);
```

## Parameters
* **p0**:
* **scale**:

## Research
```json
{
 "rva": "0x04C17310",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Same fragment instance as 0xE809, writes +0x1d8 = value / 3; always called right after the break-scale setter with 0/1/3/100 (dumpsterped, runawaycow) alongside SET_DISABLE_FRAG_DAMAGE | third blind reading agrees: _SET_OBJECT_FRAG_DAMAGE_MULTIPLIER",
 "scripthook_vi_guess": "SET_OBJECT_GLOW_IN_SAME_TEAM",
 "scripthook_vi_confidence": "inferred-medium"
}
```
