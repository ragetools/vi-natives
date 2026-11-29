---
ns: PAD
confidence: rage.tools exe-behaviour-medium
---
## _GET_INPUT_LAYER_PRESET

```c
// 0x47E1A0E4C2A8730C
int _GET_INPUT_LAYER_PRESET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB160",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(layer handle bytes id,slot): FUN_1441cb740 on the input registry DAT_14ab77b90 reads the layer slot (+0xc88+slot*0x60) entry +0x84; scripts pass 0xBB1B5FAE4489DB07(layer name) and compare with the preset hashes they add with 0xFCF521ABE199E7EF (0x86B1F5E3/0x9D7C5BDF)"
}
```
