---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SOUND_GLOBAL_INT_VARIABLE

```c
// 0x1D82BA756DD3D2ED
void _SET_SOUND_GLOBAL_INT_VARIABLE(Hash variableName, int value);
```

## Parameters
* **variableName**:
* **value**:

## Research
```json
{
 "rva": "0x04BF9490",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, int) -> 145213d60(hash, value, 0, table 14aa31a28/48): finds the named entry in a global variable table and writes the 4-byte value; twin of 449E which passes a float; shared.cs passes 0xCB2316B2 and an int | third blind reading agrees: _SET_SOUND_GLOBAL_INT_VARIABLE"
}
```
