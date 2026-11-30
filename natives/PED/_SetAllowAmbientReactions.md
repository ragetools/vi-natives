---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ALLOW_AMBIENT_REACTIONS

```c
// 0x67530AF895703165
void _SET_ALLOW_AMBIENT_REACTIONS(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD5900",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,bool) -> decision maker 144fdf400 -> 14100fb40 sets bit 1 of +0xd60; the engine reset writes it together with the non-temporary-event block bit; scripts call it with 1 right after SET_BLOCKING_OF_NON_TEMPORARY_EVENTS(ped,1) | third blind reading agrees: _SET_ALLOW_AMBIENT_EVENT_REACTIONS"
}
```
